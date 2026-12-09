# [sample] macOS 2025-10 极简 66 KB Universal Fat 原生 libcurl 表单窃密载荷实样（b9ef067f）

* **攻击类型**：其他用户行为诱骗（macOS 无界面原生窃密载荷） · 执行 / 凭据窃取与外传（直接动态链接 `libcurl` 发起进程内 HTTP 表单上传并调用 shell 管道，静态不含密码框或权限诱导 UI）
* **活跃时间与地区**：2025-10-25 首次捕获归档（来源池：`local_malwarebazaar_mac`） · 原档案未披露具体受害国家/地区、感染数量与涉案金额
* **涉事软件与样本**：
  * **恶意家族与关联线索**：`macOS-Libcurl-Infostealer`（关联同平台窃密演进线索：`[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场`）
  * **文件格式与交付名**：原始交付文件名 `7642f7bcd50f72ae34bfc24a29c8f294d257918d5bf3acdad800fc10a16e686d.curl`（实测 `67,632` 字节 Universal Fat Mach-O，魔数 `0xcafebabe`，含 `x86_64` 与 `arm64` 双架构切片）
  * **签名与证书**：无 Apple Developer ID 商业证书链；`x86_64` 切片未签名，`arm64` 切片仅含 `416` 字节 Ad-Hoc CodeDirectory（内嵌签名标识 `Launcher.bin`）
  * **依赖库与关键导入**：仅链接 `/usr/lib/libcurl.4.dylib`、`/usr/lib/libc++.1.dylib` 与 `/usr/lib/libSystem.B.dylib`（无 `AppKit` / `SwiftUI` 等图形框架）；导入 `_curl_easy_init`、`_curl_formadd`、`_curl_easy_perform`、`_popen`、`_system`、`_fork`、`_setsid` 等 `31` 项符号
  * **C2 与外联端点**：明文字符串与 URL 均为空，C2 端点及具体采集命令在编译期剥离/加密，静态不可见
  * **SHA-256**：`b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e`（原始归档 ZIP SHA-256：`e7d308ae21f7ac664b7d17c4eb67134b8e2253fa6374614d04a44bc29147b930`，体积 `7,336` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/macOS-Libcurl-Infostealer_b9ef067ffa09_b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/macOS-Libcurl-Infostealer_b9ef067ffa09d325.curl`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工投递与无商业签名双架构载荷落地

* **行为序列与强迫交互**：
  1. 2025-10-25 捕获的 `67,632` 字节裸 Universal Fat Mach-O 以 `.curl` 标识归档；依据原档案分析，此类极简原生载荷通常由前置 ClickFix 终端粘贴、假软件更新或未签名 DMG 诱饵投递并释放执行（具体投递载体未随单包留存）。
  2. 可执行体封装了 Intel (`x86_64`) 与 Apple Silicon (`arm64`) 双架构，不含有效商业开发者证书，需依赖前置社会工程学引导触发运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无界面静默启动与后台会话脱离

* **行为序列与强迫交互**：
  1. 静态核验确认样本未链接任何桌面 GUI 框架，且不含可读弹窗标题或提示文本，属于运行期无可视化界面的纯静默对照组载荷（`arm64` 切片仅保留内部 Ad-Hoc 标识 `Launcher.bin`）。
  2. 符号表包含 `_fork`、`_setsid` 与标准流重定向函数 `_freopen`，支持在后台脱离终端会话静默运行，避免向受害者暴露异常窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Shell 管道采集与本地文件处理（静态边界说明）

* **行为序列与强迫交互**：
  1. 载荷导入 `_popen`、`_pclose`、`_system` 及标准文件读写接口（`_fopen`、`_fread`、`_fwrite`、`_fclose`、`_remove`、`_getuid`），具备通过命令管道采集系统/用户数据并生成或清理临时文件的能力。
  2. 静态边界说明：具体目标凭据目录与采集指令均位于编译期剥离或加密数据中，本地静态字节未暴露任何明文文件路径或浏览器检索路径；原档案依据同族载荷将其归类为分段凭据收集阶段。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：进程内原生 `libcurl` 表单外传规避命令行审计

* **行为序列与强迫交互**：
  1. 区别于调用 `/usr/bin/curl` 子进程的传统 AppleScript 窃密器，该载荷直接动态链接系统 `/usr/lib/libcurl.4.dylib`，在进程内通过 `_curl_easy_init`、`_curl_easy_setopt`、`_curl_slist_append`、`_curl_formadd` 与 `_curl_easy_perform` 构造 HTTP 表单上传窃密数据包。
  2. 进程内 API 外传不产生 `/usr/bin/curl` 子进程命令行事件，从而规避针对 `curl` 命令行参数的传统端侧监控；C2 端点 URL 静态不可见。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat 容器与原生 `libcurl` 结构指纹（实样 `b9ef067f...curl`，67,632 字节）**：
  * **双切片容器**：`x86_64` 切片（`13,968` 字节，`ncmds=18`，无代码签名）与 `arm64` 切片（`34,864` 字节，`ncmds=19`，`416` 字节 Ad-Hoc 签名 `Launcher.bin`）。
  * **静态导入符号锚点（`31` 项符号，零明文 URL/UI 字符串）**：

```text
[Universal Fat Mach-O: 0xcafebabe (67,632 bytes)]
- Archs    : x86_64 (unsigned) | arm64 (ad-hoc "Launcher.bin", no certs)
- Dylibs   : /usr/lib/libcurl.4.dylib, /usr/lib/libc++.1.dylib, /usr/lib/libSystem.B.dylib
- libcurl  : _curl_easy_init, _curl_easy_setopt, _curl_formadd, _curl_formfree, _curl_slist_append, _curl_slist_free_all, _curl_easy_perform, _curl_easy_reset, _curl_easy_cleanup
- Exec/IO  : _fork, _setsid, _popen, _pclose, _system, _fopen, _fread, _fwrite, _fclose, _freopen, _remove, _getuid
- Strings  : 无明文 C2 URL、无浏览器目标路径、无前端 UI 文案
```

* **架构原理与防御缓解措施**：
  * **架构原理**：将传统脚本窃密器的外部 `curl` 命令调用内化为原生 `libcurl` 动态库 API 表单上传，配合极简体积裁剪与字符串剥离，隐藏命令行行为特征。
  * **防御缓解措施**：对无 Apple 开发者签名证书的 Mach-O 执行实施严格限制；在终端行为检测侧监控无签名原生进程在调用 `popen`/`system` 或遍历敏感目录后直接发起网络套接字 POST 的关联行为，而非仅依赖 `curl` 进程命令行规则。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案及本地落盘实样静态核验整理；关联事件参考：`[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场`）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档（SHA-256：`b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e`）**：[https://bazaar.abuse.ch/sample/b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e/](https://bazaar.abuse.ch/sample/b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e/)
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/macOS-Libcurl-Infostealer_b9ef067ffa09_b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/macOS-Libcurl-Infostealer_b9ef067ffa09d325.curl`
  * **语料归档本地路径**：[7642f7bcd50f72ae34bfc24a29c8f294d257918d5bf3acdad800fc10a16e686d.curl](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b9ef067ffa09d325/7642f7bcd50f72ae34bfc24a29c8f294d257918d5bf3acdad800fc10a16e686d.curl) / [b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e.zip)
