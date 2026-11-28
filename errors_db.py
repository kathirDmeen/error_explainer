# errors_db.py
# Total: 100 error types

ERROR_DB = {
    # ---------- Built-in Python errors (1-59) ----------
    "ArithmeticError": {
        "meaning": "Maths operation-la oru problem vandhu iruku.",
        "cause": "Calculation impossible (overflow, zero division maathiri).",
        "fix": "Calculation logic check pannunga, inputs valid-aa nu paarunga.",
    },
    "AssertionError": {
        "meaning": "assert statement fail aayiduchu.",
        "cause": "assert condition False-aa irundhuchu.",
        "fix": "Assert condition check pannunga, illa test-ku mattum assert vechukonga.",
    },
    "AttributeError": {
        "meaning": "Object-la illaatha attribute/method-ah use panniteenga.",
        "cause": "Spelling mistake, illa object vera type-la irukku (e.g. None).",
        "fix": "Method name check pannunga, object None-aa irukka nu paarunga.",
    },
    "BlockingIOError": {
        "meaning": "Non-blocking I/O operation ippo mudiyala (resource busy).",
        "cause": "Socket/file-la data illa, illa buffer full.",
        "fix": "Operation-ah retry pannunga, illa try/except use pannunga.",
    },
    "BrokenPipeError": {
        "meaning": "Pipe/connection-ku write panna, other side already close aayiduchu.",
        "cause": "Server/process close aayiduchu, illa output pipe close aagiduchu (e.g. | head).",
        "fix": "Connection alive-aa nu check pannunga, try/except use pannunga.",
    },
    "BufferError": {
        "meaning": "Buffer-oda operation thappu.",
        "cause": "Buffer resize panna try panniteenga, illa memoryview innum use-la irukku.",
        "fix": "Memoryview release pannunga, illa copy vechu work pannunga.",
    },
    "BytesWarning": {
        "meaning": "bytes-ah str maathiri compare/concat panniteenga (warning).",
        "cause": "bytes and str mix panrathu.",
        "fix": "str() illa bytes.decode() use panni type sariyaa vechukonga.",
    },
    "ChildProcessError": {
        "meaning": "Child process operation fail aayiduchu.",
        "cause": "Process already exit aagiduchu, illa wait panra process illa.",
        "fix": "Process status check pannunga, subprocess sariyaa start aagudha nu paarunga.",
    },
    "ConnectionAbortedError": {
        "meaning": "Connection abort aayiduchu.",
        "cause": "Network drop aagiduchu, illa other side connection cancel panniduchu.",
        "fix": "Network check pannunga, reconnect logic add pannunga.",
    },
    "ConnectionError": {
        "meaning": "Connection-la problem vandhuduchu (base class).",
        "cause": "Server offline, network down, illa firewall block.",
        "fix": "Internet/server status check pannunga, URL and port sariyaa nu paarunga.",
    },
    "ConnectionRefusedError": {
        "meaning": "Server connection-ah reject panniduchu.",
        "cause": "Server run aagala, illa port thappu.",
        "fix": "Server start aagirukka check pannunga, host and port sari-aa nu paarunga.",
    },
    "ConnectionResetError": {
        "meaning": "Connection-ah other side reset panniduchu.",
        "cause": "Server crash aayiduchu, timeout, illa network interrupt.",
        "fix": "Server logs paarunga, retry logic add pannunga.",
    },
    "DeprecationWarning": {
        "meaning": "Indha feature future-la remove aagapovudhu (warning).",
        "cause": "Old API use panrom.",
        "fix": "Documentation-la irukka new replacement method use pannunga.",
    },
    "EOFError": {
        "meaning": "Input-la end of file vandhuduchu, innum data illa.",
        "cause": "input() la Ctrl+D / Ctrl+Z press panniteenga, illa pipe/file mudinchuduchu.",
        "fix": "try/except EOFError use panni handle pannunga.",
    },
    "EncodingWarning": {
        "meaning": "Encoding specify pannama file open panniteenga (warning).",
        "cause": "open() la encoding parameter kudukkala.",
        "fix": "open(file, encoding='utf-8') nu specify pannunga.",
    },
    "EnvironmentError": {
        "meaning": "OSError-ku old peru (alias). Environment/OS related error.",
        "cause": "OS level operation fail aayiduchu.",
        "fix": "Full error message paarunga, OSError maathiri handle pannunga.",
    },
    "FileExistsError": {
        "meaning": "Create panna nenachcha file/folder already irukku.",
        "cause": "Same name file/folder munnadiye irukku.",
        "fix": "os.makedirs(path, exist_ok=True) use pannunga, illa exist check pannunga.",
    },
    "FileNotFoundError": {
        "meaning": "Neenga kuduthira file/path kidaikkala.",
        "cause": "Path thappu, illa file vera folder-la irukku.",
        "fix": "File path check pannunga, os.path.exists() use panni verify pannunga.",
    },
    "FloatingPointError": {
        "meaning": "Floating point calculation-la error vandhuduchu.",
        "cause": "Invalid floating point operation (numpy/math-la varum).",
        "fix": "Input values check pannunga, np.errstate use panni handle pannunga.",
    },
    "FutureWarning": {
        "meaning": "Indha behavior future version-la maaralam (warning).",
        "cause": "Library-oda old behaviour use panrom.",
        "fix": "Warning message-la sonna new way follow pannunga.",
    },
    "ImportError": {
        "meaning": "Module-la irundhu specific name import panna mudiyala.",
        "cause": "Name spelling thappu, illa circular import, illa version mismatch.",
        "fix": "from module import name correct-aa nu paarunga, circular import check pannunga.",
    },
    "ImportWarning": {
        "meaning": "Import related warning.",
        "cause": "Import system-la oru issue irukku.",
        "fix": "Warning message follow pannunga, import path check pannunga.",
    },
    "IndentationError": {
        "meaning": "Code indentation (space/tab) sariyaa illa.",
        "cause": "Oru block-la space count mismatch, illa tab-um space-um mix aairukku.",
        "fix": "Ellaa indentation-ayum 4 spaces-ah maathunga.",
    },
    "IndexError": {
        "meaning": "List/tuple-la illaatha index-ah access panniteenga.",
        "cause": "Index list length-ah vida perusa irukku.",
        "fix": "len(list) check pannunga, loop range-ah sariyaa set pannunga.",
    },
    "InterruptedError": {
        "meaning": "System call interrupt aayiduchu (signal vandhu).",
        "cause": "Operation nadakkum pothu signal vandhuduchu.",
        "fix": "Retry pannunga, illa try/except use pannunga.",
    },
    "IOError": {
        "meaning": "Input/Output operation fail (OSError-ku alias).",
        "cause": "File read/write problem, illa disk/permission issue.",
        "fix": "File path, permission, disk space check pannunga.",
    },
    "IsADirectoryError": {
        "meaning": "File-ku badhila directory-ah use panniteenga.",
        "cause": "Folder path-ah file maathiri open panniteenga.",
        "fix": "Path-la file name serndhu irukka nu paarunga.",
    },
    "KeyError": {
        "meaning": "Dictionary-la illaatha key-ah use panniteenga.",
        "cause": "Key exist aagala, illa spelling mistake irukku.",
        "fix": "dict.get(key, default) use pannunga, illa 'if key in dict' check pannunga.",
    },
    "LookupError": {
        "meaning": "Key/index illa (base class of KeyError, IndexError).",
        "cause": "Dictionary/list-la expected item illa.",
        "fix": "Key/index exist aagudha nu check pannunga, .get() use pannunga.",
    },
    "MemoryError": {
        "meaning": "RAM-la memory illa.",
        "cause": "Periya data oru thadavai load panniteenga, illa infinite loop memory eduthuchu.",
        "fix": "Data chunk-ah process pannunga, generator use pannunga.",
    },
    "ModuleNotFoundError": {
        "meaning": "Python-la oru module (library) kidaikkala.",
        "cause": "Library install pannala, illa venv-la irundhu install pannala.",
        "fix": "pip install {module} run pannunga.",
    },
    "NameError": {
        "meaning": "Define pannama oru variable/function use panniteenga.",
        "cause": "Spelling mistake, illa use panradhuku munnadi define pannala.",
        "fix": "Variable name check pannunga, use pannradhuku munnadi define pannunga.",
    },
    "NotADirectoryError": {
        "meaning": "Directory-nu expect panninadhu file-ah irukku.",
        "cause": "Path-la file name irukku, folder illa.",
        "fix": "Path check pannunga, os.path.isdir() use pannunga.",
    },
    "NotImplementedError": {
        "meaning": "Method implement aagala (abstract method).",
        "cause": "Child class-la method override panala.",
        "fix": "Child class-la method implement pannunga.",
    },
    "OSError": {
        "meaning": "Operating system related error vandhuduchu.",
        "cause": "File, network, permission, disk problems.",
        "fix": "errno check pannunga, path-um permission-um paarunga.",
    },
    "OverflowError": {
        "meaning": "Number romba periya aayiduchu, Python handle panna mudiyala.",
        "cause": "Exponential calculation, float range-ku mela pona.",
        "fix": "Smaller numbers use pannunga, illa decimal/numpy maathunga.",
    },
    "PendingDeprecationWarning": {
        "meaning": "Indha feature konja naal-la deprecate aagum (warning).",
        "cause": "Old API use panrom.",
        "fix": "Newer alternative use pannunga.",
    },
    "PermissionError": {
        "meaning": "File/folder access panna permission illa.",
        "cause": "Read-only file, illa vera program file-a open panni vechirukku.",
        "fix": "File close pannunga, permission check pannunga, safe-aa irundha admin-ah run pannunga.",
    },
    "ProcessLookupError": {
        "meaning": "Process kandupidikka mudiyala (PID invalid).",
        "cause": "Process already close aayiduchu.",
        "fix": "PID sariyaa nu paarunga, process alive-aa nu check pannunga.",
    },
    "RecursionError": {
        "meaning": "Function thannaiye thirumba thirumba call panniteenga.",
        "cause": "Base case illa, infinite recursion.",
        "fix": "Recursion-ku stop condition (base case) add pannunga.",
    },
    "ReferenceError": {
        "meaning": "Weak reference-oda object already illa.",
        "cause": "Object garbage collect aayiduchu.",
        "fix": "Object-ah strong reference-la vechukonga, lifetime check pannunga.",
    },
    "ResourceWarning": {
        "meaning": "File/socket close panala (warning).",
        "cause": "open() la with statement use pannala.",
        "fix": "with open(...) as f: use pannunga, illa close() call pannunga.",
    },
    "RuntimeError": {
        "meaning": "Generic runtime problem, code run aagum pothu error.",
        "cause": "Iterate panra pothu dictionary maathurukku, illa thread/async misuse.",
        "fix": "Iteration-kulla collection modify pannadha, error message-la reason paarunga.",
    },
    "RuntimeWarning": {
        "meaning": "Runtime warning (e.g. coroutine never awaited).",
        "cause": "async function-ah await panama call panniteenga.",
        "fix": "await use pannunga, illa asyncio.run() use pannunga.",
    },
    "SyntaxError": {
        "meaning": "Python code grammar-la thappu irukku.",
        "cause": "Missing colon, bracket, quotes, illa wrong syntax.",
        "fix": "Error line paarunga, colon (:) bracket () quotes '' check pannunga.",
    },
    "SyntaxWarning": {
        "meaning": "Suspicious syntax irukku (warning).",
        "cause": "Example: 'is' la literal use panrathu, illa invalid escape sequence.",
        "fix": "'is' ku pathila '==' use pannunga, raw string r'' use pannunga.",
    },
    "SystemError": {
        "meaning": "Python interpreter-la internal error.",
        "cause": "C extension bug, illa Python internal issue.",
        "fix": "Python illa library update pannunga, bug report pannunga.",
    },
    "TabError": {
        "meaning": "Tab-um space-um mix panniteenga indentation-la.",
        "cause": "Editor-la tab/space mix aagiduchu.",
        "fix": "Ellaa indentation-ayum spaces-ah maathunga (editor-la 'convert tabs to spaces').",
    },
    "TimeoutError": {
        "meaning": "Operation time-out aayiduchu.",
        "cause": "Server slow, network slow, illa wait time kammi.",
        "fix": "Timeout value increase pannunga, retry logic add pannunga.",
    },
    "TypeError": {
        "meaning": "Thappana type-oda operation panniteenga.",
        "cause": "Example: str + int, illa function-ku thappana number of arguments.",
        "fix": "str() / int() maathi convert pannunga, function arguments check pannunga.",
    },
    "UnboundLocalError": {
        "meaning": "Function-la local variable-ah value kudukkama munnadi use panniteenga.",
        "cause": "Variable assign panradhuku munnadi use panniteenga, illa global keyword illa.",
        "fix": "Variable-ah munnadi initialize pannunga, illa 'global' keyword use pannunga.",
    },
    "UnicodeDecodeError": {
        "meaning": "Bytes-ah text-ah decode panna mudiyala.",
        "cause": "File encoding thappu (e.g. UTF-8 file-ah latin-1-la read).",
        "fix": "open(..., encoding='utf-8') nu specify pannunga, illa errors='ignore' use pannunga.",
    },
    "UnicodeEncodeError": {
        "meaning": "Text-ah bytes-ah encode panna mudiyala.",
        "cause": "Terminal/file encoding support pannala (e.g. emoji, Tamil cp1252-la).",
        "fix": "encoding='utf-8' use pannunga, illa PYTHONIOENCODING=utf-8 set pannunga.",
    },
    "UnicodeError": {
        "meaning": "Unicode related error (base class).",
        "cause": "Encoding/decoding problem.",
        "fix": "Encoding explicit-ah specify pannunga, input data check pannunga.",
    },
    "UnicodeTranslateError": {
        "meaning": "str.translate-la unicode error.",
        "cause": "Translation table-la problem.",
        "fix": "Translation table check pannunga.",
    },
    "UnicodeWarning": {
        "meaning": "Unicode comparison warning.",
        "cause": "bytes vs str compare panniteenga.",
        "fix": "Compare panradhuku munnadi type sama-va nu paarunga.",
    },
    "UserWarning": {
        "meaning": "Library user-ku warning kuduthirukku.",
        "cause": "Library-la oru misuse/unexpected situation.",
        "fix": "Warning message follow pannunga, library docs paarunga.",
    },
    "ValueError": {
        "meaning": "Correct type, aana thappana value kuduthirukeenga.",
        "cause": "Example: int('abc') maathiri valid illaatha value.",
        "fix": "Input validate pannunga, try/except use pannunga.",
    },
    "ZeroDivisionError": {
        "meaning": "Zero-va vechu divide panniteenga.",
        "cause": "Divisor 0 aaga irukku.",
        "fix": "Divide panradhuku munnadi 'if divisor != 0' check pannunga.",
    },

    # ---------- Library errors (60-100) ----------
    "JSONDecodeError": {
        "meaning": "JSON string valid-aa illa, parse panna mudiyala.",
        "cause": "Empty response, HTML error page vandhuduchu, illa single quotes/trailing comma irukku.",
        "fix": "response.text print panni paarunga, json.loads() munnadi empty-aa nu check pannunga.",
    },
    "HTTPError": {
        "meaning": "Server HTTP error code (4xx/5xx) kuduthuchu.",
        "cause": "404 Not Found, 401 Unauthorized, 500 Server Error maathiri.",
        "fix": "Status code check pannunga, URL, API key, headers sariyaa nu paarunga.",
    },
    "SSLError": {
        "meaning": "SSL/TLS certificate verify aagala.",
        "cause": "Certificate expired, illa self-signed, illa system date/time thappu.",
        "fix": "System date/time check pannunga, pip install -U certifi run pannunga.",
    },
    "RequestException": {
        "meaning": "requests library-oda base error (network request fail).",
        "cause": "Network, DNS, timeout, invalid URL.",
        "fix": "URL check pannunga, internet check pannunga, timeout add pannunga.",
    },
    "MaxRetryError": {
        "meaning": "Retry limit mudinchuduchu, connection fail aayiduchu.",
        "cause": "Server down, wrong host, network block.",
        "fix": "URL, internet, proxy/firewall check pannunga.",
    },
    "NewConnectionError": {
        "meaning": "Server-ku new connection create panna mudiyala.",
        "cause": "Host thappu, server off, DNS fail.",
        "fix": "Hostname/port sariyaa nu paarunga, server running-aa nu check pannunga.",
    },
    "ProtocolError": {
        "meaning": "Server connection protocol-la broken aayiduchu.",
        "cause": "Server response midway-la close panniduchu.",
        "fix": "Retry pannunga, server logs check pannunga.",
    },
    "OperationalError": {
        "meaning": "Database operation fail (connection/table/locked maathiri).",
        "cause": "DB file locked, DB server down, wrong credentials, illa table illa.",
        "fix": "DB connection string, credentials, table name check pannunga.",
    },
    "IntegrityError": {
        "meaning": "Database constraint violate aayiduchu.",
        "cause": "Duplicate primary key, NULL value NOT NULL column-la, foreign key fail.",
        "fix": "Unique data insert pannunga, required fields check pannunga.",
    },
    "ProgrammingError": {
        "meaning": "Database-ku thappana SQL/query use panniteenga.",
        "cause": "SQL syntax thappu, table illa, parameter count thappu.",
        "fix": "SQL query print panni check pannunga, ? placeholder use pannunga.",
    },
    "DatabaseError": {
        "meaning": "Database-la generic error (base class).",
        "cause": "DB problem, SQL logic error, illa DB file corrupt.",
        "fix": "Full error message paarunga, DB file integrity check pannunga.",
    },
    "DataError": {
        "meaning": "Data value DB column-ku fit aagala.",
        "cause": "Value romba periya, wrong data type, number range-ku veliya.",
        "fix": "Data type and length check pannunga, value validate pannunga.",
    },
    "CalledProcessError": {
        "meaning": "Subprocess command error code-oda mudinchuduchu.",
        "cause": "Command fail aayiduchu, check=True use panniteenga.",
        "fix": "Command manual-ah run panni paarunga, returncode check pannunga.",
    },
    "SubprocessError": {
        "meaning": "subprocess module-la generic error.",
        "cause": "Command run panna mudiyala.",
        "fix": "Command sariyaa nu paarunga, executable install aagirukka nu check pannunga.",
    },
    "ValidationError": {
        "meaning": "Data model validation fail aayiduchu (pydantic maathiri).",
        "cause": "Wrong type, required field illa, invalid value.",
        "fix": "Input data fields check pannunga, model definition sariyaa nu paarunga.",
    },
    "ParserError": {
        "meaning": "pandas file/data parse panna mudiyala.",
        "cause": "CSV format thappu, delimiter thappu, broken quotes irukku.",
        "fix": "sep=',' illa correct delimiter use pannunga, on_bad_lines='skip' try pannunga.",
    },
    "EmptyDataError": {
        "meaning": "pandas-ku empty file kuduthirukeenga.",
        "cause": "File-la data illa, illa 0 bytes.",
        "fix": "File content check pannunga, file path sariyaa nu paarunga.",
    },
    "TemplateSyntaxError": {
        "meaning": "Template (Jinja/Django) la syntax thappu.",
        "cause": "Closing tag missing, illa tag wrong-aa close aagala.",
        "fix": "Template-la tags and braces check pannunga.",
    },
    "UndefinedError": {
        "meaning": "Jinja template-la undefined variable use panniteenga.",
        "cause": "Variable context-la kudukkala.",
        "fix": "Render pannum pothu variable pass panniyirukeengala nu check pannunga.",
    },
    "TclError": {
        "meaning": "Tkinter (GUI) la Tcl error.",
        "cause": "Widget thappana use, illa display illa (headless environment).",
        "fix": "Widget options check pannunga, display available-aa nu paarunga.",
    },
    "NoSectionError": {
        "meaning": "Config file-la section illa.",
        "cause": "Section name thappu illa file-la illa.",
        "fix": "Config file-la section name sariyaa nu paarunga.",
    },
    "NoOptionError": {
        "meaning": "Config section-la option/key illa.",
        "cause": "Option name thappu illa default value kudukkala.",
        "fix": "Config file check pannunga, get(fallback=...) use pannunga.",
    },
    "NoSuchElementException": {
        "meaning": "Selenium element kandupidikka mudiyala.",
        "cause": "Element load aagala, locator thappu, page maaridichu.",
        "fix": "WebDriverWait use pannunga, locator sariyaa nu paarunga.",
    },
    "TimeoutException": {
        "meaning": "Selenium wait time mudinchuduchu.",
        "cause": "Element varala, page slow.",
        "fix": "Wait time increase pannunga, element condition sariyaa nu paarunga.",
    },
    "StaleElementReferenceException": {
        "meaning": "Element reference old aayiduchu, page refresh aayiduchu.",
        "cause": "Page reload aayiduchu illa DOM maaridichu.",
        "fix": "Element-ah thirumba find pannunga.",
    },
    "ElementNotInteractableException": {
        "meaning": "Element click panna mudiyadha nilaiyil irukku.",
        "cause": "Element hidden illa disabled.",
        "fix": "Element visible aagura varai wait pannunga, scroll pannunga.",
    },
    "WebDriverException": {
        "meaning": "Selenium/browser driver-la general error.",
        "cause": "Driver version browser-ku match aagala, illa browser crash.",
        "fix": "ChromeDriver/geckodriver update pannunga, browser version check pannunga.",
    },
    "DuplicateKeyError": {
        "meaning": "MongoDB-la same key/unique field duplicate.",
        "cause": "Unique index irukku, same value insert panniteenga.",
        "fix": "Unique value use pannunga, illa upsert use pannunga.",
    },
    "ServerSelectionTimeoutError": {
        "meaning": "MongoDB server kandupidikka mudiyala.",
        "cause": "Server down, connection string thappu, network block.",
        "fix": "Connection string, server status, firewall check pannunga.",
    },
    "SMTPAuthenticationError": {
        "meaning": "Email server-la login fail aayiduchu.",
        "cause": "Password thappu, illa Gmail-la app password use pannala.",
        "fix": "Email/password check pannunga, app password use pannunga.",
    },
    "SMTPException": {
        "meaning": "Email sending-la generic error.",
        "cause": "Server reject panniduchu, wrong recipient, connection issue.",
        "fix": "SMTP server, port, TLS settings check pannunga.",
    },
    "ArgumentError": {
        "meaning": "argparse-la argument conflict/wrong setup.",
        "cause": "Same option rendu thadava define panniteenga.",
        "fix": "Argument names unique-aa nu paarunga.",
    },
    "ArgumentTypeError": {
        "meaning": "argparse-la type conversion fail aayiduchu.",
        "cause": "Custom type function-la error.",
        "fix": "Input format check pannunga, type function fix pannunga.",
    },
    "NoCredentialsError": {
        "meaning": "AWS credentials kidaikkala (boto3).",
        "cause": "AWS keys set pannala.",
        "fix": "aws configure run pannunga, illa environment variables set pannunga.",
    },
    "ClientError": {
        "meaning": "AWS API call-la client error (boto3).",
        "cause": "Permission illa, resource name thappu, parameter invalid.",
        "fix": "Error code paarunga, IAM permissions check pannunga.",
    },
    "GitCommandError": {
        "meaning": "Git command fail aayiduchu (GitPython).",
        "cause": "Repo illa, git install illa, merge conflict irukku.",
        "fix": "Git command manual-ah run panni paarunga.",
    },
    "ConfigurationError": {
        "meaning": "Database/app configuration thappu.",
        "cause": "Config values missing illa wrong-aa irukku.",
        "fix": "Config file/settings check pannunga.",
    },
    "ReadTimeoutError": {
        "meaning": "Server response read panna timeout aayiduchu (urllib3).",
        "cause": "Server slow, illa response romba periya.",
        "fix": "Timeout increase pannunga, retry pannunga.",
    },
    "NoRegionError": {
        "meaning": "AWS region set pannala (boto3).",
        "cause": "Region config illa.",
        "fix": "AWS_DEFAULT_REGION set pannunga, illa client create pannum pothu region_name kudunga.",
    },
    "IncompleteReadError": {
        "meaning": "asyncio-la expected bytes full-ah kidaikkala.",
        "cause": "Connection midway-la close aayiduchu.",
        "fix": "Connection stable-aa nu paarunga, retry pannunga.",
    },
    "CancelledError": {
        "meaning": "asyncio task cancel aayiduchu.",
        "cause": "Task.cancel() call aayiduchu, illa timeout.",
        "fix": "try/except asyncio.CancelledError use panni handle pannunga.",
    },
}