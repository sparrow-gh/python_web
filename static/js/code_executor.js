// Save original console methods
const originalConsole = {
    log: console.log,
    error: console.error,
    warn: console.warn,
    info: console.info,
    debug: console.debug
};

// Function to format different types of output
function formatOutput(arg) {
    if (arg === undefined) return 'undefined';
    if (arg === null) return 'null';
    if (typeof arg === 'object') {
        try {
            if (arg instanceof Error) {
                return `${arg.name}: ${arg.message}\n${arg.stack}`;
            }
            if (Array.isArray(arg)) {
                return `[${arg.map(formatOutput).join(', ')}]`;
            }
            // Handle other objects
            return JSON.stringify(arg, (key, value) => {
                if (typeof value === 'function') return '[Function]';
                if (value === undefined) return 'undefined';
                return value;
            }, 2);
        } catch (e) {
            return String(arg);
        }
    }
    return String(arg);
}

// Create a custom console for the executed code
function createCustomConsole(outputDiv) {
    const customConsole = {};
    
    // Define console methods
    const methods = ['log', 'error', 'warn', 'info', 'debug'];
    
    methods.forEach(method => {
        customConsole[method] = function() {
            // Call the original method
            originalConsole[method].apply(console, arguments);
            
            // Format the output
            const output = Array.from(arguments).map(arg => formatOutput(arg)).join(' ');
            
            // Display the output
            const outputLine = document.createElement('div');
            outputLine.className = `console-${method}`;
            
            // Add timestamp
            const timestamp = new Date().toLocaleTimeString();
            const timeSpan = document.createElement('span');
            timeSpan.className = 'text-muted me-2';
            timeSpan.textContent = `[${timestamp}]`;
            
            // Add method label
            const methodSpan = document.createElement('span');
            methodSpan.className = `badge bg-${getMethodColor(method)} me-2`;
            methodSpan.textContent = method.toUpperCase();
            
            // Add the actual message
            const messageSpan = document.createElement('span');
            messageSpan.textContent = output;
            
            outputLine.appendChild(timeSpan);
            outputLine.appendChild(methodSpan);
            outputLine.appendChild(messageSpan);
            
            outputDiv.appendChild(outputLine);
            outputDiv.scrollTop = outputDiv.scrollHeight;
        };
    });
    
    // Add console.clear() method
    customConsole.clear = function() {
        outputDiv.innerHTML = '';
    };
    
    return customConsole;
}

// Helper function to get color for different console methods
function getMethodColor(method) {
    const colors = {
        error: 'danger',
        warn: 'warning',
        info: 'info',
        debug: 'secondary',
        log: 'primary'
    };
    return colors[method] || 'secondary';
}

// Override the global console when the page loads
document.addEventListener('DOMContentLoaded', function() {
    const outputDiv = document.getElementById('codeOutput');
    if (outputDiv) {
        // Replace the global console with our custom one
        window.originalConsole = window.console;
        window.console = createCustomConsole(outputDiv);
    }
});

// Function to execute Python-like code with print support
async function executePythonCode(code, outputDiv, callback) {
    // Create a sandboxed iframe for safer execution
    const iframe = document.createElement('iframe');
    iframe.style.display = 'none';
    document.body.appendChild(iframe);
    
    // Get the iframe's window and document
    const iframeWindow = iframe.contentWindow;
    const iframeDocument = iframe.contentDocument || iframe.contentWindow.document;
    
    // Set up the iframe's environment
    iframeDocument.open();
    iframeDocument.write(`
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Code Execution Sandbox</title>
            <script>
                // Capture console output
                const logs = [];
                const originalConsole = window.console;
                
                // Override console methods
                ['log', 'error', 'warn', 'info', 'debug'].forEach(method => {
                    const originalMethod = console[method];
                    console[method] = function() {
                        logs.push({
                            type: method,
                            args: Array.from(arguments)
                        });
                        originalMethod.apply(console, arguments);
                    };
                });
                
                // Override alert
                const originalAlert = window.alert;
                window.alert = function(message) {
                    logs.push({
                        type: 'alert',
                        args: [message]
                    });
                    originalAlert(message);
                };
                
                // Function to get all logs
                window.getLogs = function() {
                    return JSON.stringify(logs);
                };
                
                // Python-like print function
                function print() {
                    console.log.apply(console, arguments);
                }
                
                // Make print available globally
                window.print = print;
            </script>
        </head>
        <body></body>
        </html>
    `);
    iframeDocument.close();
    
    // Wait for iframe to load
    return new Promise((resolve) => {
        iframe.onload = async function() {
            try {
                // Execute the code in the iframe
                iframeWindow.eval(`
                    (async () => {
                        try {
                            ${code}
                            return { success: true, result: typeof result !== 'undefined' ? result : undefined };
                        } catch (error) {
                            return { 
                                success: false, 
                                error: {
                                    name: error.name,
                                    message: error.message,
                                    stack: error.stack
                                }
                            };
                        }
                    })()
                `).then(async (result) => {
                    // Get the logs from the iframe
                    const logs = JSON.parse(iframeWindow.getLogs());
                    
                    // Clean up
                    document.body.removeChild(iframe);
                    
                    // Process the result and logs
                    if (result.success) {
                        resolve({
                            success: true,
                            result: result.result,
                            logs: logs
                        });
                    } else {
                        resolve({
                            success: false,
                            error: result.error,
                            logs: logs
                        });
                    }
                }).catch(error => {
                    document.body.removeChild(iframe);
                    resolve({
                        success: false,
                        error: {
                            name: 'ExecutionError',
                            message: error.message,
                            stack: error.stack
                        },
                        logs: []
                    });
                });
            } catch (error) {
                document.body.removeChild(iframe);
                resolve({
                    success: false,
                    error: {
                        name: 'ExecutionError',
                        message: error.message,
                        stack: error.stack
                    },
                    logs: []
                });
            }
        };
    });
}

// Make the executePythonCode function available globally
window.executePythonCode = executePythonCode;
