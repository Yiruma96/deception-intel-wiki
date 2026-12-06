---
type: sample-analysis
title: "Windows 2026-10 ClearFake 伪装 Electron 归档 app2.asar（实为 534 KB gzip+marshal Python 字节码，ctypes.VirtualProtect(0x40) 内存拉起 PE 实样）"
track: "ClickFix"
platform: "Windows"
family: "ClearFake-FakeASAR-PyLoader"
sha256: "729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a"
sample_date: "2026-10-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/729f917a016df231/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip"
parent_page: "[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
attack_surface: ["Windows-ClickFix-ClearFake", "Python-Fileless-Memory-PE-Loader"]
coercion_mechanisms: ["clearfake-electron-app-asar-extension-masquerade"]
evasion_techniques: ["fake-electron-asar-extension-disguise", "gzip-marshal-python-bytecode-packing", "ctypes-virtualprotect-rwx-cfunc-memory-exec"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-10 ClearFake 伪装 Electron 归档 app2.asar（实为 534 KB gzip+marshal Python 字节码，ctypes.VirtualProtect(0x40) 内存拉起 PE 实样）

> 归属主线：`ClickFix` | 平台：`Windows` | 家族：`ClearFake-FakeASAR-PyLoader` | 关联事件页：[[[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a` |
| **归档 SHA-256（MalwareBazaar）** | `729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a` |
| **原始样本名 / 格式 / 体积** | `app2.asar` / `js` / `534,730` bytes |
| **捕获时间 / 家族标签** | `2026-10-06` / `ACRStealer` |
| **本地解压样本路径（永久留存）** | [729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/729f917a016df231/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.js) |
| **本地原始加密归档（永久留存）** | [729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-06 捕获的 **ClearFake 投递 `ACRStealer` 的高隐蔽跨运行时载荷 `app2.asar`**（534 KB）。尽管文件名刻意伪装成 Electron 桌面应用的资源打包格式 `.asar`（试图借白进程或合法软件目录浑水摸鱼），实测解码证实其本质是一段 **`import gzip,marshal; exec(marshal.loads(gzip.decompress(...)))`** Python 压缩字节码；安全解压其内层 628 KB 字节码后可见完整无文件 PE 加载器：解析内嵌 `0x5A4D`（MZ）PE 头结构（`SizeOfRawData`、`MajorSubsystemVersion`），调用 **`ctypes.windll.kernel32.VirtualProtect(ptr, len, 0x40, byref(old_protect))`** 将缓冲区设为 RWX，随后以 **`ctypes.CFUNCTYPE(None)(addrPtr)()`** 直接在 Python 进程内存中拉起 `ACRStealer`！

### 实测字节级取证证据
- 伪 `.asar` 实为 Python 压缩字节码：外层 `import gzip,marshal` + `exec(marshal.loads(gzip.decompress(b'\x1f\x8b...')))`（解压后 628,122 字节）。
- 内层内存 RWX 执行铁证：`usesTime=0x5A4D`、`ctypes.windll.kernel32.VirtualProtect.__call__(ptr, len, 0x40, ...)`、`ctypes.CFUNCTYPE.__call__(None)(addrPtr)()`。

## 3. 端到端诱骗与执行链条

ClearFake ClickFix 一阶段拉取便携 Python 解释器与伪装扩展名 `app2.asar` -> `python.exe app2.asar` 解压 marshal 字节码 -> `VirtualProtect(0x40)` + `CFUNCTYPE` 无文件执行 `ACRStealer` 窃取凭据与加密钱包。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 校验 `.asar` 魔数/文本头，凡非 ASAR 头而含 `gzip.decompress`+`marshal.loads` 直接判黑；`HSDR` 阻断便携/未知 Python 进程调用 `VirtualProtect(PAGE_EXECUTE_READWRITE)` 并执行堆内存函数指针。
