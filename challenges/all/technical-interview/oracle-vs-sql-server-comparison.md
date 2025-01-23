# So sánh Oracle và SQL Server

## 1. Thực thi song song (Parallel Execution)

- **Oracle**:
  - Hỗ trợ thực thi song song cho cả truy vấn **SELECT** và các thao tác DML (Data Manipulation Language) như **INSERT**, **UPDATE**, **DELETE**.
  - Giúp tăng hiệu suất trong xử lý các tác vụ lớn và phức tạp. 
    ```sql
    -- Ví dụ Oracle thực thi song song
    SELECT /*+ PARALLEL(employees, 4) */ * FROM employees;
    ```

- **SQL Server**:
  - Chủ yếu hỗ trợ thực thi song song cho các truy vấn **SELECT**.
  - Các thao tác DML thường được thực thi tuần tự, gây hạn chế trong một số trường hợp.
    ```sql
    -- Ví dụ SQL Server thực thi song song
    SELECT * FROM employees OPTION (MAXDOP 4);
    ```

**Nguồn tham khảo**: [Hevo Data](https://hevodata.com/learn/oracle-vs-sql-server/)

---

## 2. Phân vùng dữ liệu (Partitioning)

- **Oracle**:
  - Cung cấp tính năng **sub-partitioning**, cho phép quản lý dữ liệu linh hoạt và tối ưu hóa hiệu suất.
    ```sql
    -- Oracle Partitioning
    CREATE TABLE sales (
        sale_id NUMBER, 
        sale_date DATE,
        amount NUMBER
    )
    PARTITION BY RANGE (sale_date) (
        PARTITION p1 VALUES LESS THAN (TO_DATE('2022-01-01', 'YYYY-MM-DD')),
        PARTITION p2 VALUES LESS THAN (TO_DATE('2023-01-01', 'YYYY-MM-DD'))
    );
    ```

- **SQL Server**:
  - Hỗ trợ phân vùng dữ liệu nhưng không phong phú như Oracle.
    ```sql
    -- SQL Server Partitioning
    CREATE PARTITION FUNCTION myRangePF1 (DATETIME) 
    AS RANGE LEFT FOR VALUES ('2022-01-01', '2023-01-01');

    CREATE PARTITION SCHEME myRangePS1 
    AS PARTITION myRangePF1 ALL TO ([PRIMARY]);

    CREATE TABLE sales (
        sale_id INT,
        sale_date DATETIME,
        amount MONEY
    )
    ON myRangePS1(sale_date);
    ```

**Nguồn tham khảo**: [Futuramo](https://futuramo.com/blog/oracle-vs-sql-server-head-to-head-comparison/)

---

## 3. Quản lý khóa và leo thang khóa (Lock Handling and Escalation)

- **Oracle**:
  - Dùng cơ chế khóa row-level (mức hàng) và tránh leo thang khóa.
  - Khi INSERT/UPDATE, Oracle chỉ khóa các hàng bị ảnh hưởng.
    ```sql
    -- Oracle lock kiểm soát
    UPDATE employees SET salary = salary + 1000 WHERE department_id = 10;
    ```

- **SQL Server**:
  - Dùng cơ chế lock escalation, chuyển từ row-level sang table-level khi quá nhiều khóa.
    ```sql
    -- SQL Server lock escalation
    UPDATE employees SET salary = salary + 1000 WHERE department_id = 10;
    ```

**Nguồn tham khảo**: [GeeksforGeeks](https://www.geeksforgeeks.org/comparisons-between-oracle-vs-sql-server/)

---

## 4. Mô hình nhất quán dữ liệu (Consistency Models)

- **Oracle**:
  - Dùng undo tablespace để đảm bảo truy vấn thấy dữ liệu nhất quán theo thời điểm bắt đầu.
    ```sql
    -- Oracle Undo Tablespace
    CREATE UNDO TABLESPACE undotbs1 DATAFILE 'undotbs1.dbf' SIZE 10M AUTOEXTEND ON;

    ALTER SYSTEM SET UNDO_TABLESPACE = undotbs1;
    ```

- **SQL Server**:
  - Sử dụng snapshot isolation.
  - Có thể yêu cầu thêm bộ nhớ cho dữ liệu tạm thời.
    ```sql
    -- SQL Server Snapshot Isolation
    ALTER DATABASE MyDatabase
    SET ALLOW_SNAPSHOT_ISOLATION ON;

    BEGIN TRANSACTION;
    SELECT * FROM sales;
    COMMIT;
    ```

**Nguồn tham khảo**: [The Knowledge Academy](https://www.theknowledgeacademy.com/blog/difference-between-oracle-and-sql/)

---

## 5. Công nghệ Flashback (Flashback Technology)

- **Oracle**:
  - Hỗ trợ Flashback, cho phép khôi phục dữ liệu một cách nhanh chóng khi gây lỗi.
    ```sql
    -- Oracle Flashback
    FLASHBACK TABLE employees TO TIMESTAMP (SYSTIMESTAMP - INTERVAL '1' HOUR);
    ```

- **SQL Server**:
  - Không có tính năng Flashback.

**Nguồn tham khảo**: [Hevo Data](https://hevodata.com/learn/oracle-vs-sql-server/)

---

## 6. Real Application Clusters (RAC)

- **Oracle**:
  - Hỗ trợ RAC cho phép nhiều server hoạt động đồng thời, cung cấp high availability.
  - **Ví dụ cấu hình RAC**:
    ```sql
    -- Oracle RAC Service Example
    srvctl add service -d orcl -s myservice -r orcl1,orcl2
    ```

- **SQL Server**:
  - Sử dụng Always On Availability Groups.

**Nguồn tham khảo**: [Futuramo](https://futuramo.com/blog/oracle-vs-sql-server-head-to-head-comparison/)

---

## 7. Định dạng hệ thống tệp (File System Format)

- **Oracle**:
  - Sử dụng ASM (Định dạng tệp quản lý tự động), an toàn nhưng khó cấu hình.
    ```sql
    -- Oracle ASM Configuration
    CREATE DISKGROUP data1 NORMAL REDUNDANCY 
    DISK '/dev/sda1' NAME data1_disk1;
    ```

- **SQL Server**:
  - Sử dụng hệ thống tệp OS.
    ```sql
    -- SQL Server File Storage
    CREATE DATABASE TestDB 
    ON PRIMARY (NAME = TestDB_Data, FILENAME = 'C:\SQLData\TestDB.mdf');
    ```

**Nguồn tham khảo**: [Guru Software](https://www.gurusoftware.com/oracle-vs-sql-server-an-in-depth-comparison/)

---

## 8. Môi trường runtime (Runtime Environment)

- **Oracle**:
  - Hỗ trợ nhiều OS như Unix, Linux, Windows.
  - **Tại sao quan trọng đối với doanh nghiệp đa nền tảng**:
    - Các doanh nghiệp thường sử dụng nhiều hệ điều hành để đáp ứng các nhu cầu khác nhau, chẳng hạn như máy chủ Unix/Linux cho hiệu suất cao và bảo mật, hoặc Windows cho tính thân thiện với người dùng và các ứng dụng cụ thể.
    ```sql
    -- Oracle Multiplatform Compatibility Example
    SELECT * FROM v$version;
    ```

- **SQL Server**:
  - Hỗ trợ Windows là chính, từ 2017 mới hỗ trợ Linux.
  - Phạm vi hẹp hơn, hạn chế khả năng triển khai trên các hệ điều hành khác.
    ```sql
    -- SQL Server Version
    SELECT @@VERSION;
    ```

**Nguồn tham khảo**: [Hevo Data](https://hevodata.com/learn/oracle-vs-sql-server/)

---

## 9. Báo cáo DIRT (Data Integrity and Recovery Test)

- **Oracle**:
  - Kiểm tra toàn vẹn dữ liệu tự động qua DIRT reports.
    ```sql
    -- Oracle Data Integrity Check
    SELECT * FROM V$DATABASE_BLOCK_CORRUPTION;
    ```

- **SQL Server**:
  - Cũng cung cấp tính năng tương tự nhưng không toàn diện như Oracle.
    ```sql
    -- SQL Server Data Integrity Check
    DBCC CHECKDB ('TestDB');
    ```

**Nguồn tham khảo**: [DBServ](https://dbserv.com/blog/ms-sql-vs-oracle/)

---

## 10. Khôi phục tự động (Automatic Recovery)

- **Oracle**:
  - Hỗ trợ khôi phục tự động, nhanh và linh hoạt.
    ```sql
    -- Oracle Automatic Recovery Example
    RECOVER DATABASE;
    ```

- **SQL Server**:
  - Cung cấp automated recovery nhưng không đầy đủ bằng Oracle.
    ```sql
    -- SQL Server Recovery Example
    RESTORE DATABASE TestDB FROM DISK = 'C:\Backup\TestDB.bak';
    ```

---

