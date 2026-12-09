# [sample] APT_macOS_WSStager_DarwinARM64_34KB_8fed438e（macOS ARM64 超轻 WebSocket 阶段加载器 ws_stager_darwin_arm64）

* **攻击类型**：APT 模块化分阶段加载器（34.6 KB 超轻量 Apple Silicon ARM64 Mach-O 一阶段加载器 · 伪装内核线程名与 Socket 拉取二阶段后门）
* **活跃时间与地区**：2026 年归档捕获（关联 `VShell` 跨平台 Go 远控体系） · 面向 Apple Silicon（ARM64）macOS 目标 · 实测二进制体积仅 `34,627` 字节（约 34.6 KB），较全功能 Go 后门大幅缩减一阶段落地体积与符号暴露面
* **涉事软件与样本**：
  * **家族与构建标识**：`WS-Stager-Darwin`（代码签名 `CodeDirectory` 标识为 `ws_stager_darwin_arm64`；关联二阶段远控体系 `VShell`）
  * **载体形态与签名**：macOS `arm64` Mach-O 可执行文件（`34,627` 字节，魔数 `cffaedfe0c000001`；`Ad-Hoc` 临时签名，无 Apple 开发者证书与 Entitlements）
  * **内嵌通信与落地伪装指标**：硬编码 IP `179[.]199[.]199[.]11`、HTTP 请求模板 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1`、伪装旧版 Windows Firefox 的 `User-Agent`、隐藏落地路径 `/tmp/.X1-unix`（`./.X1-unix`）、日志路径 `/tmp/log_de.log` 及伪装 Linux 内核工作线程名 `[kworker/0:2]`
  * **SHA-256 哈希**：
    * 主载荷 Mach-O：`8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d`
    * 原始归档 ZIP：`828c9cbde332e50f191380d369a768233e6db617b6cd75eca705b40bd39b0dbb`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WS-Stager-Darwin_8fed438ede57_8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WS-Stager-Darwin_8fed438ede573781.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：一阶段极简跳板投递落地

* **行为序列与强迫交互**：
  1. **分阶段降维投递**：在针对 Apple Silicon（ARM64）macOS 设备的 APT 渗透链中，攻击者不直接投放数兆字节的大型 Go/跨平台远控后门（如 5.5 MB `VShell`），而是先行投放仅 `34,627` 字节的极简一阶段加载器 `ws_stager_darwin_arm64`。
  2. **剥离静态资源**：二进制仅依赖系统基础动态库 `/usr/lib/dyld` 与 `/usr/lib/libSystem.B.dylib`，不包含任何图标、应用包资源、Objective-C 类或前端 GUI 框架。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（载荷本身为无界面控制台级 Mach-O 加载器）。

#### 阶段 2：Ad-Hoc 临时签名与轻量符号规避

* **行为序列与强迫交互**：
  1. **Ad-Hoc 签名满足 ARM64 强制签名要求**：由于 Apple Silicon 平台要求可执行 Mach-O 至少具备临时签名才能运行，载荷采用 `Ad-Hoc` 签名并保留工程构建名 `ws_stager_darwin_arm64`，未申请 Apple Developer ID 公证证书。
  2. **极简编译压低静态特征**：加载命令仅 `17` 条（`ncmds=17`），符号表高度精简（`sym_count=28`），全文件仅包含 `85` 条可提取字符串，无任何 Swift/Objective-C 运行时元数据及 GUI 弹窗线索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台执行，不呈现窗口或交互提示）。

#### 阶段 3：发起 Socket/HTTP 隧道请求拉取二阶段载荷

* **行为序列与强迫交互**：
  1. **原始 BSD Socket 建立连接**：加载器不依赖高级 `NSURLSession` 框架，而是直接调用底层 POSIX 符号 `_gethostbyname`、`_inet_addr`、`_socket`、`_setsockopt` 与 `_connect` 向控制端（如内嵌目标 `179[.]199[.]199[.]11`）建立 TCP 通信通道。
  2. **伪装浏览器头发送请求**：通过 `_send` 与 `_recv` 构造请求 `GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1`（携带参数与 `Host: %s:%d`），并将 `User-Agent` 伪装为 `Mozilla/5.0 (Windows NT 6.1; rv:48.0) Gecko/20100101 Firefox/48.0` 以混入常规 HTTP/WebSocket 流量并拉取二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐蔽落地/进程伪装执行二阶段后门

* **行为序列与强迫交互**：
  1. **伪装 X11 临时套接字路径与内核线程名**：二进制内嵌 `/tmp/.X1-unix`（`./.X1-unix`）、`/tmp/log_de.log` 与 `[kworker/0:2]` 字符标识，通过 `_fopen`/`_fwrite`/`_fclose`、`_chmod` 赋权、`_fork` 派生子进程及 `_execvp` 拉起二阶段可执行程序，并将进程展示名伪装成类似 Linux 内核工作线程的 `[kworker/0:2]` 或隐藏于 X11 临时目录名下。
  2. **二阶段接管与清理**：待二阶段主控后门（如 `VShell` 等大体积远控植入体）接管宿主并完成持久化后，加载器配合 `_remove` 清理临时痕迹并退出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apple Silicon 极简 Mach-O 结构特征（实样 `8fed438ede573781.macho` `34,627` 字节实测）**：
  * 文件头魔数 `cffaedfe 0c000001`（64 位小端 `arm64` Mach-O），包含 `17` 个加载命令（`ncmds=17`）与 `28` 个符号（`sym_count=28`）；`Ad-Hoc` 签名 `CodeDirectory` 标识为 `ws_stager_darwin_arm64`，无证书链、无 Entitlements、无 Swift/ObjC 运行时依赖，仅链接系统基础库：
    ```text
    /usr/lib/dyld
    /usr/lib/libSystem.B.dylib
    ```
* **全量底层网络、文件与进程派生导入符号**：
  * 加载器直接通过 POSIX C 运行时原语完成联网下载、赋权与进程替换，完全绕开高层 Cocoa 网络与进程封装：
    ```text
    _socket  _connect  _send  _recv  _setsockopt  _gethostbyname  _inet_addr
    _fopen   _fwrite   _fclose  _access  _chmod  _remove  _realpath$DARWIN_EXTSN
    _fork    _execvp   _setenv  _sleep   _exit
    ```
* **硬编码 C2、伪装 UA 与落地隐藏路径明文锚点**：
  * 从二进制 `__TEXT.__cstring` 段直接提取出全部关键网络请求模板、C2 地址及进程伪装字符串：
    ```text
    ws_stager_darwin_arm64
    179.199.199.11
    GET /?a=%s&h=%s&t=%s&p=%d HTTP/1.1
    Host: %s:%d
    User-Agent: Mozilla/5.0 (Windows NT 6.1; rv:48.0) Gecko/20100101 Firefox/48.0
    /tmp/.X1-unix
    ./.X1-unix
    /tmp/log_de.log
    [kworker/0:2]
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增独立外部网页报告（本档案依据原始样本逆向档案与本地落盘实样静态提取整理）。
* **真实下载样本**：
  * `WS-Stager-Darwin`（`8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho`）| SHA-256：`8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d`（归档 ZIP SHA-256：`828c9cbde332e50f191380d369a768233e6db617b6cd75eca705b40bd39b0dbb`）| 来源：`MalwareBazaar`（`MalwareBazaar_MacLocal`） | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/WS-Stager-Darwin_8fed438ede57_8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/WS-Stager-Darwin_8fed438ede573781.macho`
