[Back to Documentation](README.md)

# Scripts and macros

RubberOrca can keep automation on the board in two forms.

| | Macros | Scripts |
| :--- | :--- | :--- |
| Storage | NVS slots `m0` to `m15` | LittleFS files in `/scripts/` |
| Size limit | 1023 bytes each | 32 KB each, 64 files |
| Syntax | RubberOrca command chain | DuckyScript lines or RubberOrca commands |
| Best for | Short, repeated actions | Longer sequences |

## Macros

```bash
rubberorca macro define m0 'type "git status" && enter'
rubberorca macro run m0
```

A macro can run another macro, up to two levels in total. Defining a slot again replaces its contents.

## Scripts

`save` creates or replaces a file. `append` adds a new line to it. One command carries at most 1024 bytes, so build longer files with several `append` calls.

```bash
rubberorca script save demo.orca 'REM open an editor first'
rubberorca script append demo.orca 'DEFAULT_DELAY 40'
rubberorca script append demo.orca 'STRINGLN Hello from LittleFS'
rubberorca script run demo.orca
rubberorca script del demo.orca
```

To see what is stored, run:

```bash
rubberorca script list
```

Version 0.1.4 and earlier of the Python package cannot show the list and report `Invalid ACK framing`. Upgrade the package, or keep `make monitor` open on the board's USB port while you send the command over BLE.

Names may contain letters, digits, `_`, and `-`, up to 32 characters, with an optional `.orca` or `.txt` extension.

### Supported script lines

| Line | Behavior |
| :--- | :--- |
| `REM text`, `# text` | Comment. |
| `STRING text` | Types text. |
| `STRINGLN text` | Types text and presses Enter. |
| `DELAY ms` | Waits 1 to 30000 ms. |
| `DEFAULT_DELAY ms`, `DEFAULTDELAY ms` | Waits after each later line, 0 to 30000 ms. |
| `ENTER`, `TAB`, `BACKSPACE`, `ESC`, `SPACE` | Presses the key. |
| `UP`, `DOWN`, `LEFT`, `RIGHT` | Presses an arrow key. |
| `F1` to `F12` | Presses a function key. |
| `GUI r`, `CTRL ALT t`, `SHIFT TAB` | Presses a combination. It must start with `GUI`, `CTRL`, `ALT`, or `SHIFT`. |
| Any [RubberOrca command](../README.md#commands) | Runs it unchanged, for example `media mute`. |

Keywords are not case-sensitive. Lines are limited to 255 bytes. A script stops at the first line that fails and returns error code `1`.

To end a macro or script early, run `rubberorca stop`. It also releases any held keys.

`REPEAT` and other DuckyScript control flow are not supported yet. See the [roadmap](../ROADMAP.md).
