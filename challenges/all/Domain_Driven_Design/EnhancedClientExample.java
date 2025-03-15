// Import necessary packages
import java.util.List;
import java.util.Map;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.Executors;
import java.util.concurrent.ScheduledExecutorService;
import java.util.concurrent.TimeUnit;
import java.util.function.Supplier;
import java.util.logging.Logger;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

// ========== AUDIT LOGGING ==========

class AuditLogger {
    private static final Logger logger = Logger.getLogger(AuditLogger.class.getName());
    
    public void logOperation(String operation, String entityType, String entityId, String username) {
        String logMessage = String.format(
            "[AUDIT] Operation: %s, Entity: %s, ID: %s, User: %s, Timestamp: %s",
            operation, entityType, entityId, username, System.currentTimeMillis()
        );
        logger.info(logMessage);
    }
    
    public void logTranslation(String sourceType, String targetType, String entityId) {
        String logMessage = String.format(
            "[AUDIT] Translation from %s to %s for entity ID: %s, Timestamp: %s",
            sourceType, targetType, entityId, System.currentTimeMillis()
        );
        logger.info(logMessage);
    }
    
    public void logError(String operation, String entityType, String entityId, String errorMessage) {
        String logMessage = String.format(
            "[AUDIT] ERROR in %s on %s ID: %s, Message: %s, Timestamp: %s",
            operation, entityType, entityId, errorMessage, System.currentTimeMillis()
        );
        logger.severe(logMessage);
    }
}

// ========== VALIDATION LAYER ==========

class ValidationException extends RuntimeException {
    public ValidationException(String message) {
        super(message);
    }
}

interface Validator<T> {
    void validate(T entity) throws ValidationException;
}

class CustomerValidator implements Validator<Customer> {
    private static final Pattern PHONE_PATTERN = Pattern.compile("^\\d{3}-\\d{3}-\\d{4}$"); 
    private static final Pattern ZIP_PATTERN = Pattern.compile("^\\d{5}(-\\d{4})?$");
    
    @Override
    public void validate(Customer customer) throws ValidationException {
        // ID validation
        if (customer.getId() == null || customer.getId().trim().isEmpty()) {
            throw new ValidationException("Customer ID cannot be empty");
        }
        
        // Name validation
        if (customer.getFullName() == null || customer.getFullName().trim().isEmpty()) {
            throw new ValidationException("Customer name cannot be empty");
        }
        
        // At least one part of address should be present
        Address address = customer.getAddress();
        if (address == null || (address.getStreetAddress() == null || address.getStreetAddress().trim().isEmpty())) {
            throw new ValidationException("Street address is required");
        }
        
        // ZIP validation if present
        if (address.getZipCode() != null && !address.getZipCode().trim().isEmpty()) {
            if (!ZIP_PATTERN.matcher(address.getZipCode()).matches()) {
                throw new ValidationException("Invalid ZIP code format");
            }
        } else {
            throw new ValidationException("ZIP code is required");
        }
        
        // Phone validation
        PhoneNumber phone = customer.getPhone();
        if (phone == null || phone.getNumber() == null || phone.getNumber().trim().isEmpty()) {
            throw new ValidationException("Phone number is required");
        } else if (!PHONE_PATTERN.matcher(phone.getNumber()).matches()) {
            throw new ValidationException("Invalid phone number format (should be XXX-XXX-XXXX)");
        }
        
        // Discount tier validation is implicit in the enum
    }
}

// ========== ENHANCED CACHING ==========

interface Cache<K, V> {
    V get(K key);
    void put(K key, V value);
    void evict(K key);
    void clear();
}

class CustomerCache implements Cache<String, Customer> {
    private final Map<String, CacheEntry<Customer>> cache = new ConcurrentHashMap<>();
    private final long timeToLiveMs;
    private final int maxSize;
    private final ScheduledExecutorService cleanupExecutor;
    
    public CustomerCache(long timeToLiveSeconds, int maxSize) {
        this.timeToLiveMs = timeToLiveSeconds * 1000;
        this.maxSize = maxSize;
        this.cleanupExecutor = Executors.newScheduledThreadPool(1);
        
        // Schedule periodic cleanup of expired entries
        cleanupExecutor.scheduleAtFixedRate(this::evictExpiredEntries, 
                                           timeToLiveSeconds / 2, 
                                           timeToLiveSeconds / 2, 
                                           TimeUnit.SECONDS);
    }
    
    @Override
    public Customer get(String key) {
        CacheEntry<Customer> entry = cache.get(key);
        
        if (entry == null) {
            return null;
        }
        
        if (System.currentTimeMillis() - entry.getTimestamp() > timeToLiveMs) {
            cache.remove(key);
            return null;
        }
        
        // Update timestamp on access (keep frequently used items)
        entry.updateTimestamp();
        return entry.getValue();
    }
    
    @Override
    public void put(String key, Customer value) {
        // Evict oldest entries if cache is full
        if (cache.size() >= maxSize && !cache.containsKey(key)) {
            evictOldestEntry();
        }
        
        cache.put(key, new CacheEntry<>(value));
    }
    
    @Override
    public void evict(String key) {
        cache.remove(key);
    }
    
    @Override
    public void clear() {
        cache.clear();
    }
    
    private void evictExpiredEntries() {
        long now = System.currentTimeMillis();
        List<String> expiredKeys = cache.entrySet().stream()
            .filter(e -> now - e.getValue().getTimestamp() > timeToLiveMs)
            .map(Map.Entry::getKey)
            .collect(Collectors.toList());
        
        expiredKeys.forEach(cache::remove);
    }
    
    private void evictOldestEntry() {
        if (cache.isEmpty()) return;
        
        String oldestKey = cache.entrySet().stream()
            .min(Map.Entry.comparingByValue((e1, e2) -> 
                 Long.compare(e1.getTimestamp(), e2.getTimestamp())))
            .map(Map.Entry::getKey)
            .orElse(null);
        
        if (oldestKey != null) {
            cache.remove(oldestKey);
        }
    }
    
    static class CacheEntry<T> {
        private final T value;
        private long timestamp;
        
        public CacheEntry(T value) {
            this.value = value;
            this.timestamp = System.currentTimeMillis();
        }
        
        public T getValue() {
            return value;
        }
        
        public long getTimestamp() {
            return timestamp;
        }
        
        public void updateTimestamp() {
            this.timestamp = System.currentTimeMillis();
        }
    }
}

// ========== ADVANCED RETRY POLICY ==========

interface RetryPolicy {
    void execute(Runnable operation, String context) throws CustomerServiceException;
    <T> T execute(Supplier<T> operation, String context) throws CustomerServiceException;
}

class ExponentialBackoffRetry implements RetryPolicy {
    private final int maxRetries;
    private final long initialDelayMs;
    private final double backoffMultiplier;
    private final long maxDelayMs;
    private final AuditLogger auditLogger;
    
    public ExponentialBackoffRetry(int maxRetries, long initialDelayMs, 
                                   double backoffMultiplier, long maxDelayMs,
                                   AuditLogger auditLogger) {
        this.maxRetries = maxRetries;
        this.initialDelayMs = initialDelayMs;
        this.backoffMultiplier = backoffMultiplier;
        this.maxDelayMs = maxDelayMs;
        this.auditLogger = auditLogger;
    }
    
    @Override
    public void execute(Runnable operation, String context) throws CustomerServiceException {
        executeInternal(() -> {
            operation.run();
            return null;
        }, context);
    }
    
    @Override
    public <T> T execute(Supplier<T> operation, String context) throws CustomerServiceException {
        return executeInternal(operation, context);
    }
    
    private <T> T executeInternal(Supplier<T> operation, String context) throws CustomerServiceException {
        int attempts = 0;
        long delay = initialDelayMs;
        Exception lastException = null;
        
        while (attempts < maxRetries) {
            try {
                return operation.get();
            } catch (Exception e) {
                lastException = e;
                attempts++;
                
                if (attempts < maxRetries) {
                    auditLogger.logError("Retry", "Operation", context, 
                                        "Retry " + attempts + " of " + maxRetries + ": " + e.getMessage());
                    
                    try {
                        Thread.sleep(Math.min(delay, maxDelayMs));
                    } catch (InterruptedException ie) {
                        Thread.currentThread().interrupt();
                        throw new CustomerServiceException("Retry interrupted", ie);
                    }
                    
                    delay = (long) (delay * backoffMultiplier);
                }
            }
        }
        
        // If we've exhausted retries, throw the last exception
        throw new CustomerServiceException("Operation failed after " + maxRetries + " retries: " + context, 
                                         lastException);
    }
}

// ========== ASYNCHRONOUS PROCESSING ==========

class AsyncOperationResult<T> {
    private final CompletableFuture<T> future;
    private final String operationId;
    
    public AsyncOperationResult(CompletableFuture<T> future, String operationId) {
        this.future = future;
        this.operationId = operationId;
    }
    
    public CompletableFuture<T> getFuture() {
        return future;
    }
    
    public String getOperationId() {
        return operationId;
    }
    
    public boolean isDone() {
        return future.isDone();
    }
    
    public T getResult() throws Exception {
        try {
            return future.get();
        } catch (Exception e) {
            throw new CustomerServiceException("Failed to retrieve result for operation " + operationId, e);
        }
    }
}

// ========== ENHANCED REPOSITORY WITH ALL EXTENSIONS ==========

class EnhancedCustomerRepository {
    private final LegacyCustomerSystem legacySystem;
    private final CustomerTranslator translator;
    private final Cache<String, Customer> cache;
    private final RetryPolicy retryPolicy;
    private final Validator<Customer> validator;
    private final AuditLogger auditLogger;
    private final String currentUser;  // Would normally come from security context
    
    public EnhancedCustomerRepository(
            LegacyCustomerSystem legacySystem,
            CustomerTranslator translator,
            Cache<String, Customer> cache,
            RetryPolicy retryPolicy,
            Validator<Customer> validator,
            AuditLogger auditLogger,
            String currentUser) {
        this.legacySystem = legacySystem;
        this.translator = translator;
        this.cache = cache;
        this.retryPolicy = retryPolicy;
        this.validator = validator;
        this.auditLogger = auditLogger;
        this.currentUser = currentUser;
    }
    
    public Customer findById(String id) {
        // Check cache first
        Customer cachedCustomer = cache.get(id);
        if (cachedCustomer != null) {
            auditLogger.logOperation("READ_FROM_CACHE", "Customer", id, currentUser);
            return cachedCustomer;
        }
        
        // Cache miss, get from legacy system with retry
        Customer customer = retryPolicy.execute(() -> {
            LegacyCustomer legacyCustomer = legacySystem.findCustomerById(id);
            if (legacyCustomer == null) {
                throw new CustomerServiceException("Customer not found with ID: " + id);
            }
            
            // Audit the translation
            auditLogger.logTranslation("LegacyCustomer", "Customer", id);
            
            // Translate to domain model
            return translator.toModern(legacyCustomer);
        }, "findById:" + id);
        
        // Cache the result
        cache.put(id, customer);
        
        // Audit the read operation
        auditLogger.logOperation("READ", "Customer", id, currentUser);
        
        return customer;
    }
    
    public void save(Customer customer) {
        // Validate before saving
        validator.validate(customer);
        
        // Save with retry
        retryPolicy.execute(() -> {
            // Translate to legacy model
            LegacyCustomer legacyCustomer = translator.toLegacy(customer);
            
            // Audit the translation
            auditLogger.logTranslation("Customer", "LegacyCustomer", customer.getId());
            
            // Save in legacy system
            int result = legacySystem.saveCustomer(legacyCustomer);
            LegacyErrorTranslator.handleErrorCode(result, "save");
            
            return null;
        }, "save:" + customer.getId());
        
        // Update cache
        cache.put(customer.getId(), customer);
        
        // Audit the save operation
        auditLogger.logOperation("SAVE", "Customer", customer.getId(), currentUser);
    }
    
    public void delete(String id) {
        // Delete with retry
        retryPolicy.execute(() -> {
            int result = legacySystem.deleteCustomer(id);
            LegacyErrorTranslator.handleErrorCode(result, "delete");
            return null;
        }, "delete:" + id);
        
        // Remove from cache
        cache.evict(id);
        
        // Audit the delete operation
        auditLogger.logOperation("DELETE", "Customer", id, currentUser);
    }
    
    public void saveAll(List<Customer> customers) {
        // Validate all customers
        for (Customer customer : customers) {
            validator.validate(customer);
        }
        
        // Save batch with retry
        retryPolicy.execute(() -> {
            LegacyCustomer[] legacyCustomers = customers.stream()
                .map(customer -> {
                    // Audit each translation
                    auditLogger.logTranslation("Customer", "LegacyCustomer", customer.getId());
                    return translator.toLegacy(customer);
                })
                .toArray(LegacyCustomer[]::new);
            
            int[] results = legacySystem.processCustomerBatch(legacyCustomers);
            
            // Handle any errors in the batch
            for (int i = 0; i < results.length; i++) {
                if (results[i] != LegacyCustomerSystem.SUCCESS) {
                    String customerId = customers.get(i).getId();
                    throw new CustomerServiceException("Failed to save customer in batch: " + customerId);
                }
            }
            
            return null;
        }, "saveAll:batch");
        
        // Update cache for all customers
        for (Customer customer : customers) {
            cache.put(customer.getId(), customer);
            // Audit each save operation
            auditLogger.logOperation("SAVE_BATCH", "Customer", customer.getId(), currentUser);
        }
    }
    
    // Asynchronous operations
    
    public AsyncOperationResult<Customer> findByIdAsync(String id) {
        String operationId = "async-find-" + id + "-" + System.currentTimeMillis();
        
        CompletableFuture<Customer> future = CompletableFuture.supplyAsync(() -> {
            try {
                return findById(id);
            } catch (Exception e) {
                auditLogger.logError("ASYNC_FIND", "Customer", id, e.getMessage());
                throw e;
            }
        });
        
        return new AsyncOperationResult<>(future, operationId);
    }
    
    public AsyncOperationResult<Void> saveAsync(Customer customer) {
        String operationId = "async-save-" + customer.getId() + "-" + System.currentTimeMillis();
        
        CompletableFuture<Void> future = CompletableFuture.runAsync(() -> {
            try {
                save(customer);
            } catch (Exception e) {
                auditLogger.logError("ASYNC_SAVE", "Customer", customer.getId(), e.getMessage());
                throw e;
            }
        });
        
        return new AsyncOperationResult<>(future, operationId);
    }
    
    public AsyncOperationResult<Void> deleteAsync(String id) {
        String operationId = "async-delete-" + id + "-" + System.currentTimeMillis();
        
        CompletableFuture<Void> future = CompletableFuture.runAsync(() -> {
            try {
                delete(id);
            } catch (Exception e) {
                auditLogger.logError("ASYNC_DELETE", "Customer", id, e.getMessage());
                throw e;
            }
        });
        
        return new AsyncOperationResult<>(future, operationId);
    }
    
    public AsyncOperationResult<Void> saveAllAsync(List<Customer> customers) {
        String operationId = "async-save-batch-" + System.currentTimeMillis();
        
        CompletableFuture<Void> future = CompletableFuture.runAsync(() -> {
            try {
                saveAll(customers);
            } catch (Exception e) {
                auditLogger.logError("ASYNC_SAVE_BATCH", "Customer", "batch", e.getMessage());
                throw e;
            }
        });
        
        return new AsyncOperationResult<>(future, operationId);
    }
}

// ========== ENHANCED SERVICE WITH ALL EXTENSIONS ==========

class EnhancedCustomerService {
    private final EnhancedCustomerRepository repository;
    
    public EnhancedCustomerService(EnhancedCustomerRepository repository) {
        this.repository = repository;
    }
    
    // Synchronous methods
    
    public Customer getCustomer(String id) {
        return repository.findById(id);
    }
    
    public void createCustomer(Customer customer) {
        repository.save(customer);
    }
    
    public void updateCustomer(Customer customer) {
        repository.save(customer);
    }
    
    public void removeCustomer(String id) {
        repository.delete(id);
    }
    
    public void importCustomers(List<Customer> customers) {
        repository.saveAll(customers);
    }
    
    // Asynchronous methods
    
    public AsyncOperationResult<Customer> getCustomerAsync(String id) {
        return repository.findByIdAsync(id);
    }
    
    public AsyncOperationResult<Void> createCustomerAsync(Customer customer) {
        return repository.saveAsync(customer);
    }
    
    public AsyncOperationResult<Void> updateCustomerAsync(Customer customer) {
        return repository.saveAsync(customer);
    }
    
    public AsyncOperationResult<Void> removeCustomerAsync(String id) {
        return repository.deleteAsync(id);
    }
    
    public AsyncOperationResult<Void> importCustomersAsync(List<Customer> customers) {
        return repository.saveAllAsync(customers);
    }
}

// ========== USAGE EXAMPLE WITH ALL EXTENSIONS ==========

class EnhancedClientExample {
    public static void main(String[] args) throws Exception {
        // Create components
        LegacyCustomerSystem legacySystem = new LegacyCustomerSystem();
        CustomerTranslator translator = new CustomerAdapter();
        AuditLogger auditLogger = new AuditLogger();
        
        // Create cache (10 second TTL, max 100 entries)
        Cache<String, Customer> cache = new CustomerCache(10, 100);
        
        // Create retry policy (3 retries, 1000ms initial delay, 2x backoff, 10000ms max delay)
        RetryPolicy retryPolicy = new ExponentialBackoffRetry(3, 1000, 2.0, 10000, auditLogger);
        
        // Create validator
        Validator<Customer> validator = new CustomerValidator();
        
        // Create repository
        EnhancedCustomerRepository repository = new EnhancedCustomerRepository(
            legacySystem, 
            translator, 
            cache, 
            retryPolicy, 
            validator, 
            auditLogger,
            "admin"
        );
        
        // Create service
        EnhancedCustomerService customerService = new EnhancedCustomerService(repository);
        
        // Create a new customer
        Customer newCustomer = new Customer(
            "CUST-001",
            "Jane Smith",
            new Address("456 Pine Street", "Suite 789", "54321"),
            new PhoneNumber("555-987-6543"),
            DiscountTier.GOLD
        );
        
        try {
            System.out.println("=== Synchronous operations ===");
            
            // Create, retrieve, update, and delete a customer synchronously
            customerService.createCustomer(newCustomer);
            Customer retrievedCustomer = customerService.getCustomer("CUST-001");
            System.out.println("Retrieved customer: " + retrievedCustomer.getFullName());
            
            Customer updatedCustomer = new Customer(
                retrievedCustomer.getId(),
                retrievedCustomer.getFullName(),
                retrievedCustomer.getAddress(),
                retrievedCustomer.getPhone(),
                DiscountTier.PLATINUM
            );
            customerService.updateCustomer(updatedCustomer);
            customerService.removeCustomer("CUST-001");
            
            System.out.println("\n=== Asynchronous operations ===");
            
            // Asynchronous example
            Customer asyncCustomer = new Customer(
                "CUST-002",
                "Bob Johnson",
                new Address("789 Oak Road", "Apt 101", "98765"),
                new PhoneNumber("555-321-7890"),
                DiscountTier.SILVER
            );
            
            // Create customer asynchronously
            AsyncOperationResult<Void> createOp = customerService.createCustomerAsync(asyncCustomer);
            createOp.getFuture().join();  // Wait for completion
            System.out.println("Async create completed");
            
            // Retrieve customer asynchronously (from cache)
            AsyncOperationResult<Customer> getOp = customerService.getCustomerAsync("CUST-002");
            Customer asyncRetrievedCustomer = getOp.getFuture().join();
            System.out.println("Async retrieved customer: " + asyncRetrievedCustomer.getFullName());
            
            // Update customer asynchronously
            Customer asyncUpdatedCustomer = new Customer(
                asyncRetrievedCustomer.getId(),
                asyncRetrievedCustomer.getFullName(),
                asyncRetrievedCustomer.getAddress(),
                asyncRetrievedCustomer.getPhone(),
                DiscountTier.GOLD
            );
            AsyncOperationResult<Void> updateOp = customerService.updateCustomerAsync(asyncUpdatedCustomer);
            updateOp.getFuture().join();
            System.out.println("Async update completed");
            
            // Delete customer asynchronously
            AsyncOperationResult<Void> deleteOp = customerService.removeCustomerAsync("CUST-002");
            deleteOp.getFuture().join();
            System.out.println("Async delete completed");
            
            // Batch operations asynchronously
            List<Customer> batchCustomers = List.of(
                new Customer("CUST-003", "Alice Green", 
                            new Address("123 Elm St", "", "12345"), 
                            new PhoneNumber("555-111-2222"), 
                            DiscountTier.BRONZE),
                new Customer("CUST-004", "Tom White", 
                            new Address("456 Maple Ave", "Unit 7", "67890"), 
                            new PhoneNumber("555-333-4444"), 
                            DiscountTier.SILVER)
            );
            
            AsyncOperationResult<Void> batchOp = customerService.importCustomersAsync(batchCustomers);
            batchOp.getFuture().join();
            System.out.println("Async batch import completed");
            
        } catch (ValidationException e) {
            System.err.println("Validation error: " + e.getMessage());
        } catch (CustomerServiceException e) {
            System.err.println("Service error: " + e.getMessage());
        } catch (Exception e) {
            System.err.println("Unexpected error: " + e.getMessage());
            e.printStackTrace();
        }
    }
}
