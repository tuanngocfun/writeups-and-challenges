# Lab: Understanding XSS via `eval()`

## Objective

This lab demonstrates a Cross-Site Scripting (XSS) vulnerability introduced by the improper use of the JavaScript `eval()` function. You will interact with a demonstration page that processes input using both a vulnerable (`eval()`) and a safe (direct assignment) method. This will help you understand how the vulnerability works and why `eval()` with untrusted input is dangerous.

## Required File

*   `xss_eval_demo.html` (Download this file)

## Setup Instructions

1.  **Download:** Get the `xss_eval_demo.html` file onto your computer.
2.  **Open in Browser:** Double-click the `xss_eval_demo.html` file. It should open directly in your web browser (like Chrome, Firefox, Edge, Safari). No web server or special setup is required.

## The Demo Page Explained

The page is divided into three main sections:

1.  **Dangerous Code (using eval):** This section takes user input and uses the `eval()` function to process it. This is the *vulnerable* part.
2.  **Safe Code (direct assignment):** This section takes user input but processes it safely using direct variable assignment. This demonstrates the *correct* approach.
3.  **URL Parameter Parsing Demo:** This section simulates how parameters from a URL might be processed unsafely using `eval()` versus a safe approach.

Each section has a "log" area that shows you what the code is doing behind the scenes, similar to what might appear in server logs or a developer console.

## Exploitation Guide

Follow these steps to trigger the XSS vulnerability and observe the difference between safe and unsafe handling.

### Part 1: Exploiting the Direct Input Field

1.  **Focus on the "Dangerous Code" panel (left side).**
2.  **Identify the Input Field:** Find the text box inside this panel. It might initially contain `test`.
3.  **Enter the Malicious Payload:** Replace the content of the input field with the following exact text:
    ```
    test' + alert('XSS Attack via Input!') + '
    ```
    *   **Explanation:** This input is crafted to break out of the string context within the `eval()` call.
        *   `test'` closes the initial string `'test`.
        *   `+ alert('XSS Attack via Input!') +` concatenates a call to the `alert()` function.
        *   `'` opens a new string, ensuring the overall `eval()` statement remains syntactically valid *after* our malicious code is injected.
4.  **Click the "Process Input" button** within the "Dangerous Code" panel.
5.  **Observe the Result:**
    *   **An alert box should pop up** in your browser displaying the message "XSS Attack via Input!". This confirms that the JavaScript code (`alert(...)`) you injected was executed by the browser.
    *   **Examine the "dangerousLog":** Look at the log entries below the button. Pay close attention to the line highlighted yellow (e.g., `Executing: data['value'] = 'test' + alert('XSS Attack via Input!') + '';`). This shows the exact string that was passed to `eval()`, including your malicious injection. You'll also see the subsequent log entries, potentially including an error if the `alert` disrupted expected flow, or the final `data.value` assignment.

### Part 2: Testing the Safe Input Field

1.  **Focus on the "Safe Code" panel (right side).**
2.  **Enter the *Same* Malicious Payload:** Copy the exact same payload into the input field in this panel:
    ```
    test' + alert('XSS Attack via Input!') + '
    ```
3.  **Click the "Process Input" button** within the "Safe Code" panel.
4.  **Observe the Result:**
    *   **NO alert box appears.** The browser does not execute the `alert()` function.
    *   **Examine the "safeLog":** Look at the log entries. You will see the input received, the safe assignment line highlighted (e.g., `Executing: data['value'] = userInput;`), and the final result. Notice that the `data.value` now *contains* the literal string `test' + alert('XSS Attack via Input!') + '`, but it was never executed as code.

### Part 3: Exploiting Unsafe URL Parameter Parsing

This simulates an attacker crafting a malicious URL.

1.  **Focus on the "URL Parameter Parsing Demo" section at the bottom.**
2.  **Click the "Simulate Unsafe URL Parameter Parsing" button.**
3.  **Observe the Result:**
    *   **An alert box should pop up** displaying "URL XSS!". This shows that code embedded within a simulated URL parameter was executed via `eval()`.
    *   **Examine the "urlParsingLog":** See how the simulated URL parameter `data=malicious'+alert('URL%20XSS!')+'` was processed. The log shows the `eval()` call being constructed and executed with the malicious payload (e.g., `EXECUTING: data.data='malicious'+alert('URL%20XSS!')+'';`). Note: `%20` is the URL encoding for a space, which browsers often handle automatically when executing the alert.

### Part 4: Testing Safe URL Parameter Parsing

1.  **Focus again on the "URL Parameter Parsing Demo" section.**
2.  **Click the "Simulate Safe URL Parameter Parsing" button.**
3.  **Observe the Result:**
    *   **NO alert box appears.**
    *   **Examine the "urlParsingLog":** Notice how the `data` parameter's value, including the `malicious'+alert(...)` part, is treated as a literal string and assigned directly to the `data.data` property (e.g., `EXECUTING: data[t_p[0]] = t_p[1];`). It is stored as data, not executed as code.

## Conclusion & Key Takeaway

This lab demonstrates that using `eval()` to process strings that contain or are constructed from untrusted user input is extremely dangerous. It allows an attacker to inject arbitrary JavaScript code that will be executed by the browser in the context of the vulnerable website.

**The safe approach is to always treat user input as data, not executable code.** Use direct assignment or safe, context-aware methods provided by frameworks or libraries to handle dynamic content. Avoid `eval()` on untrusted input at all costs.