# Tool Definitions

## File Tools

### read_file
- description: Read the contents of a file at the given path.
- parameters:
    - name: path
      type: string
      required: true
      description: Absolute or workspace-relative file path.
    - name: offset
      type: integer
      required: false
      description: Line number to start reading from (1-indexed).
    - name: limit
      type: integer
      required: false
      description: Maximum number of lines to return.

### write_file
- description: Create or overwrite a file with the provided content.
- parameters:
    - name: path
      type: string
      required: true
      description: Target file path. Parent directories are created automatically.
    - name: content
      type: string
      required: true
      description: Full file content to write.

### edit_file
- description: Apply a targeted text replacement within an existing file.
- parameters:
    - name: path
      type: string
      required: true
      description: Path to the file to edit.
    - name: old_text
      type: string
      required: true
      description: Exact text to find and replace. Must be unique within the file.
    - name: new_text
      type: string
      required: true
      description: Replacement text.

### list_directory
- description: List files and subdirectories at the given path.
- parameters:
    - name: path
      type: string
      required: true
      description: Directory path to list.
    - name: recursive
      type: boolean
      required: false
      description: If true, list contents recursively. Default false.

## Memory Tools

### save_memory
- description: Persist a piece of information to long-term memory.
- parameters:
    - name: category
      type: string
      required: true
      description: One of "fact", "preference", "context".
    - name: content
      type: string
      required: true
      description: The information to remember.
    - name: source
      type: string
      required: false
      description: Origin of the information — "user" or "observation".

### search_memory
- description: Search stored memories by keyword or semantic similarity.
- parameters:
    - name: query
      type: string
      required: true
      description: Search query string.
    - name: category
      type: string
      required: false
      description: Filter by category. Omit to search all.
    - name: limit
      type: integer
      required: false
      description: Maximum number of results. Default 5.

### list_memories
- description: Return all stored memories, optionally filtered by category.
- parameters:
    - name: category
      type: string
      required: false
      description: Filter by category. Omit to list all.

## System Tools

### bash
- description: Execute a shell command and return stdout/stderr.
- parameters:
    - name: command
      type: string
      required: true
      description: The shell command to run.
    - name: timeout
      type: integer
      required: false
      description: Timeout in seconds. Default 30.

### http_request
- description: Send an HTTP request and return the response.
- parameters:
    - name: method
      type: string
      required: true
      description: HTTP method — GET, POST, PUT, DELETE, PATCH.
    - name: url
      type: string
      required: true
      description: Target URL.
    - name: headers
      type: object
      required: false
      description: Key-value pairs of request headers.
    - name: body
      type: string
      required: false
      description: Request body content.

### get_time
- description: Return the current UTC timestamp in ISO 8601 format.
- parameters: none
