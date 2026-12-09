# [APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留

* **攻击类型**：国家级 APT 跨平台内存级与原生轻量加载器远控渗透（`Snowlight` / `ws_stager_darwin_arm64` 一阶段轻量化加载器 + `VShell` Go 语言多架构远控后门 + `Garble` 混淆与 `HISTFILE` 反取证清除）
* **活跃时间与地区**：2026 年 11 月至 12 月持续活跃（`Snowlight` 样本捕获于 `2026-11-14`；`VShell` 双架构样本捕获于 `2026-12-06`） · 覆盖亚太及全球多起 UNC5174 关联 Linux 与 macOS 定向入侵行动（重点波及 Apple Silicon ARM64 与 x86_64 macOS 研发及运维终端） · 实测本地归档涵盖 3 份独立核心载荷（体积分别为 `34,627` 字节加载器与 `5,636,096` 字节 Go 远控主体）
* **涉事软件与样本**：
  * **威胁家族与关联组织**：`VShell`、`Snowlight`、`WS-Stager-Darwin`（多起行动关联 `UNC5174`）
  * **核心载荷与签名信息**：
    * `WS-Stager-Darwin`（`8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d`）：ARM64 Mach-O，`34,627` 字节，Ad-Hoc 临时签名（`signing_id=ws_stager_darwin_arm64`，无苹果开发者证书链与 Entitlements）
    * `Snowlight (UNC5174)`（`b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66`）：ARM64 Mach-O，`34,627` 字节，Ad-Hoc 临时签名（`signing_id=ws_stager_darwin_arm64`，无证书与 Entitlements）
    * `VShell` x86_64 Go 主体（`3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c`，交付名 `vshell_115_89_98_94_d64_3e327ad58e77.macho`）：x86_64 Go 静态二进制，`5,636,096` 字节（约 5.50 MB），完全未签名（`signed=false`）
    * 关联同批次样本记录：2026-12-06 同日 ARM64 精简变种 `5cd648be`（`1.73` MB）及 Wave 30 2026-12 ARM64 `VShell`（`68112aee`）
  * **C2 与系统落地路径**：
    * `Snowlight` 关联 C2 与路径：`45[.]192[.]213[.]11`（请求模板 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1`），临时目录 `/tmp/[.]X1-unix` 与 `/tmp/log_de[.]log`
    * `VShell` 关联 C2 与路径：`115[.]89[.]98[.]94`（x86_64 样本 `3e327ad5` 关联）与 `119[.]91[.]208[.]61`（ARM64 变种 `5cd648be` 关联）；持久化 `/Library/LaunchAgents/`；反取证环境变量 `HISTFILE=/tmp/[.]del`
  * **本地样本总库路径**：
    * `WS-Stager-Darwin`：SHA-256 `8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WS-Stager-Darwin_8fed438ede57_8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WS-Stager-Darwin_8fed438ede573781.macho`
    * `Snowlight (UNC5174)`：SHA-256 `b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Snowlight_(UNC5174)_b4507d1dbf43_b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Snowlight_(UNC5174)_b4507d1dbf431ac6.bin`
    * `VShell`：SHA-256 `3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/VShell_3e327ad58e77_3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/VShell_3e327ad58e773812.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：面向研发与运维终端的初始切入与超轻量加载器投递

* **行为序列与强迫交互**：
  1. 攻击者通过定向社工脚本、恶意研发依赖或弱口令服务边界切入目标 macOS（含 Apple Silicon ARM64）或 Linux 终端，避免直接投递数兆字节的大型后门引起怀疑或检测拦截。
  2. 首先落地仅 `34,627` 字节（约 33 KB）的极简一阶段原生 ARM64 加载器（如 `Snowlight` 或 `WS-Stager-Darwin`），两类加载器均不具备任何图形窗口、应用图标或提示弹窗，纯后台静默运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（载荷为无前端界面的后台加载器与远控二进制）。

#### 阶段 2：极简一阶段 C2 指纹上报与二阶段载荷拉取

* **行为序列与强迫交互**：
  1. **`Snowlight` 裸套接字 HTTP 信标模式**：加载器摒弃高层网络库，直接调用底层 POSIX `_connect` 套接字向硬编码 C2 IP `45[.]192[.]213[.]11` 发送极简查询请求 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1`，上报宿主机架构（`a`）、主机名（`h`）、类型（`t`）及进程/端口标识（`p`）。
  2. **隐藏临时目录落地与执行**：`Snowlight` 将拉取的二阶段 `VShell` 远控载荷写入伪装成 Unix 套接字的隐藏目录 `/tmp/[.]X1-unix` 与日志伪装文件 `/tmp/log_de[.]log`，随后通过 `_chmod` 赋予可执行权限并调用 `_execvp` 原地替换进程拉起二阶段后门。
  3. **`WS-Stager-Darwin` WebSocket 跳板模式**：另一分支（签名构建标识 `ws_stager_darwin_arm64`）将导入符号与可读字符串剥离至极简（仅 28 个符号），通过 WebSocket 隧道拉取并展开大型二阶段载荷，进一步降低落地体积与静态可见度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Go 语言 `VShell` 多架构远控驻留与反取证接管

* **行为序列与强迫交互**：
  1. 二阶段 `VShell` 远控主体同时提供 `x86_64`（`5,636,096` 字节，`3e327ad5`）与 `ARM64`（`5cd648be`、`68112aee`）原生构建，覆盖 Intel 与 Apple Silicon 双架构环境，并通过 `/Library/LaunchAgents/` 写入驻留项维持开机/登录自启。
  2. 远控回连 C2（分别关联 `115[.]89[.]98[.]94` 与 `119[.]91[.]208[.]61`）建立加密通信信道，提供交互式反向 Shell、文件传输与端口代理转发能力，并命中 `launchd` 与 `wallet` 相关指标。
  3. 当攻击者启动交互式 Shell 执行横向渗透与开发者凭据搜集时，载荷环境配置 `HISTFILE=/tmp/[.]del`，防止操作命令留存于受害者 `~/.zsh_history` 或 `~/.bash_history` 中以抹除取证痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`WS-Stager-Darwin`（`8fed438e`）与 `Snowlight`（`b4507d1d`）极简 Mach-O 结构实证**：
  * 二者均为 `34,627` 字节的 64 位 ARM64 原生 Mach-O 可执行文件（文件魔数 `cffaedfe0c000001`，`cputype=0x0100000c`），加载命令 `ncmds=17`、符号总数 `sym_count=28`，完全剥离 ObjC 类、Swift 运行时依赖与 UI 资源。
  * 代码签名均为 Ad-Hoc 临时签名（`adhoc=true`），CodeDirectory 保留工程构建标识 `ws_stager_darwin_arm64`（无开发者证书链与 Entitlements）。
  * `Snowlight` 样本级逆向提取出裸套接字 HTTP 探测模板与隐蔽落盘路径（`b4507d1d` 本地实样静态可读字符串密度极低，可打印率 `0.059`，共 `56` 条字符串，含 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1`）：
    ```text
    GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1
    45[.]192[.]213[.]11
    /tmp/[.]X1-unix
    /tmp/log_de[.]log
    ```
* **`VShell`（`3e327ad5`）Go 静态编译与符号混淆特征**：
  * `5,636,096` 字节 64 位 `x86_64` Mach-O 静态二进制（魔数 `cffaedfe07`），`ncmds=13`、`LC_SYMTAB sym_count=10932`，无任何代码签名（`code_sig.signed=false`，`certs=[]`、`entitlements=[]`）。
  * 静态链接 `CoreFoundation` 与 `/System/Library/Frameworks/Security.framework` 框架，可打印率低（`0.132`，共 `657` 条明文字符串）；原样本逆向分析记录检出 Go **Garble** 包名随机化混淆特征（如 `*Bv8s0uBqAhP.http2ErrCode`）以及反取证环境变量字符串 `HISTFILE=/tmp/[.]del`（上述混淆符号与 C2/路径明文在纯明文字符串抽取中被深度剥离，需结合动态运行或符号恢复确认）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案依据原旧档案及本地 MalwareBazaar 归档实样逆向整理）
* **真实下载样本**：
  * `WS-Stager-Darwin` | SHA-256：`8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d` | 来源：`MalwareBazaar` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WS-Stager-Darwin_8fed438ede57_8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WS-Stager-Darwin_8fed438ede573781.macho`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/8fed438ede573781/8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho`）
  * `Snowlight (UNC5174)` | SHA-256：`b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66` | 来源：`MalwareBazaar` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Snowlight_(UNC5174)_b4507d1dbf43_b4507d1dbf431ac6e2de7668d3ede2ae4677774a7cbb0d127b2255c0ec1c7e66.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Snowlight_(UNC5174)_b4507d1dbf431ac6.bin`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/b4507d1dbf431ac6/b4507d1dbf431ac6.bin`）
  * `VShell` | SHA-256：`3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c` | 来源：`MalwareBazaar` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/VShell_3e327ad58e77_3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/VShell_3e327ad58e773812.macho`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/3e327ad58e773812/3e327ad58e7738129e41ded156d204fe655cee7e7e163232ee4b4303f26aec8c.macho`）
