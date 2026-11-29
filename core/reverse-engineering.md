# Reverse Engineering Architecture & Protocols

Incorporating methodologies from [morluto/rea](https://github.com/morluto/rea) (Reverse Engineer Anything) and [cyberkaida/reverse-engineering-assistant](https://github.com/cyberkaida/reverse-engineering-assistant) (ReVa). This module establishes the operational standard for analyzing compiled binaries, web bundles, mobile packages, and dynamic runtimes without source code.

---

## 1. Route by Target First

Always classify the target artifact before selecting tools or workflows:

| Target Type | Primary Analysis Engine | Execution Protocol |
| :--- | :--- | :--- |
| **Native Binaries (PE, ELF, Mach-O)** | Ghidra, Rizin, Cutter, GDB | Static disassembly, symbol resolution, localized pseudocode extraction. |
| **Electron & Web Bundles** | AST Deobfuscator, Source Map Recovers | Unpack ASAR, recover TypeScript/source maps, extract API routes. |
| **Android Applications (APK, AAB)** | JADX, Apktool, Android ADB | Decompile DEX to Java, verify signature schemes (v1–v3), inspect Manifest. |
| **Dynamic Runtimes & Memory** | Frida, GDB, LLDB | Process attachment, dynamic method hooking, memory inspection, SSL unpinning. |
| **Network & Protocols** | TShark, Wireshark, Fiddler SAZ | Packet capture decoding, WebSocket protocol tracing, TLS handshake analysis. |

---

## 2. Context Optimization & Anti-Hallucination

Dumping entire disassembly files or thousands of lines of decompiled code into an LLM's context window degrades reasoning and causes severe hallucinations.

### The Localized Pseudocode Rule
1. **Target Identification:** Identify the specific function, entrypoint, or export of interest using symbol tables (`nm`, `readelf`, `dumpbin`) or string references.
2. **Narrow Decompilation:** Decompile **only** the target procedure and its immediate callers/callees (`xrefs`).
3. **Symbol Renaming (Reconstruction):** Progressively rename obfuscated variables (`uVar1` $\to$ `sessionToken`, `FUN_00401020` $\to$ `decryptPayload`) based on observed cross-references and library calls.
4. **Never Guess Logic:** If a control flow branch depends on an unanalyzed sub-function, inspect that function directly rather than inventing its behavior.

---

## 3. Dynamic Instrumentation with Frida

When static analysis is hindered by packers, encryption, or heavy control-flow flattening, use dynamic runtime observation.

### Safe Instrumentation Lifecycle:
1. **Target Attachment:** Spawn or attach to the target process in a controlled sandbox.
2. **Hooking Targeted APIs:** Hook exported libraries (`libc.so`, `kernel32.dll`, `libcrypto.so`) to inspect parameters before and after execution:
   ```javascript
   Interceptor.attach(Module.getExportByName("libnative.so", "validateLicense"), {
       onEnter: function (args) {
           console.log("[*] License key input:", Memory.readUtf8String(args[0]));
       },
       onLeave: function (retval) {
           console.log("[*] Return value:", retval.toInt32());
       }
   });
   ```
3. **Memory Inspection:** Read strings and byte arrays from heap allocations rather than attempting static cryptographic key recovery.

---

## 4. Web & Electron Deobfuscation

1. **ASAR Unpacking:** Extract package resources using `npx asar extract app.asar ./unpacked`.
2. **Source Map Recovery:** Scan unpacked files for `.map` files or embedded inline `sourceMappingURL=data:application/json;base64,...`.
3. **AST Reconstruction:** Format minified code using AST formatters (Prettier / Babel) to restore readability before analyzing security boundaries.
