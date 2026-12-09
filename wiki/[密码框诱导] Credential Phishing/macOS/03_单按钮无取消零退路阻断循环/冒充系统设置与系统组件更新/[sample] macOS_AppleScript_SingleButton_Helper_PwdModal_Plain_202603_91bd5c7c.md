# [sample] macOS 2026-03 明文 AppleScript 单按钮假系统密码框窃密实样（xxx89413）

* **攻击类型**：凭据钓鱼（密码框诱导）· 明文 AppleScript 脚本弹出无取消键单按钮假助手密码框并调用 `dscl` 死循环验密窃密
* **活跃时间与地区**：2026-03-06 首次捕获（MalwareBazaar 在野样本，作为同日 50.83 KB 多态混淆样本 `2b528e87` 的未混淆对照母本且共享同一 C2）；未披露具体国家/地区与感染人数。
* **涉事软件与样本**：
  * 恶意家族：`AMOS-MacSync-AppleScript` / `AMOS (AtomicStealer)`
  * 交付归档与载荷实体：`xxx89413.zip`（外层归档 `7,626` 字节，SHA-256 `91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc`）；解压唯一成员为明文 AppleScript 文本文件 `xxx89413`（实体体积 `16,590` 字节 / 16.59 KB，SHA-256 前缀 `46730bba...`）
  * 硬编码 C2：`hxxp://172[.]94[.]9[.]250`
  * 窃密目标清单：系统钥匙串（`Keychains/login.keychain-db`、`security find-generic-password -ga "Chrome"` → `masterpass-chrome`）；浏览器（`Chrome`、`Brave`、`Edge`、`Vivaldi`、`Opera`、`Arc`）；加密钱包（`Electrum`、`Exodus`、`Wasabi`、`Sparrow`、`Atomic`）
  * 样本 SHA-256：`91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc`（关联归档记录引用哈希 `46e518d18875ecd0749d3fce39e82861e965f6927a76673de70820f4a0e15b1c`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-MacSync-AppleScript_91bd5c7ce5da_91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-MacSync-AppleScript_91bd5c7ce5da1747.zip`（归档留存路径：`corpus/samples/unpacked/91bd5c7ce5da1747/xxx89413.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：明文 AppleScript 脚本投递与 `osascript` 触发

* **行为序列与强迫交互**：
  1. 攻击者通过 ClickFix 终端命令粘贴或无签名伪装安装引导投递压缩包 `xxx89413.zip`（7,626 字节）。
  2. 解包释放出 16,590 字节无扩展名明文 AppleScript 脚本 `xxx89413`，随后由系统 `osascript` 直接解释执行，作为同日 50.83 KB 多态混淆版本的未混淆母本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无取消键单按钮假助手密码框死循环索密

* **行为序列与强迫交互**：
  1. 脚本执行 `display dialog` 弹出高仿原生系统弹窗，标题伪装为 `"Application wants to install helper"`，利用 `with icon imagePath` 加载自定义应用图标冒充系统安装助手，并启用 `default answer ""` 与 `with hidden` 隐藏用户输入的密码字符。
  2. 弹窗按钮仅配置 `{"Continue"}`（默认按钮 `"Continue"`），彻底剥离 `Cancel` 取消按钮，并设置 `giving up after 150`（150 秒后自动关闭），迫使用户只能输入口令确认或被频繁弹窗干扰。
  3. 用户提交输入后，脚本通过 `do shell script` 调用 `dscl . authonly`（配合 `quoted form of username` 与 `quoted form of password_entered`）校验本机账户口令真伪；校验失败或超时关闭后立即重弹同款单按钮弹窗，直至获取真实开机密码。
* **真实诱骗原话 / 界面文案**：

> **【脚本实测提取完整弹窗界面文案】**
> * `"Application wants to install helper"`（对话框标题：应用程序想要安装辅助程序）
> * `"Required Application Helper. Please enter device password to continue."`（需要应用辅助程序。请输入设备密码以继续。）
> * `"Continue"`（单一默认确认按钮）

![阶段 2 实景 1（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：运行明文载荷 `xxx89413` 后直接弹出标题为 `Application wants to install helper`、附带系统挂锁图标且仅保留单按钮 `Continue`（无 `Cancel` 按钮）的假密码框](../../../../assets/samples/macos/91bd5c7ce5da_sequoia_ai_step1.png)

![阶段 2 实景 2（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：输入错误口令 `wrong123` 回车提交后，`dscl . authonly` 校验失败立即原位重弹同款单按钮假密码框（随后实测按 `Esc` 键亦无法关闭退出，形成死循环）](../../../../assets/samples/macos/91bd5c7ce5da_sequoia_ai_step2.png)

#### 阶段 3：钥匙串、多浏览器与加密钱包横扫及 HTTP 外传

* **行为序列与强迫交互**：
  1. 校验获取真实开机密码后，脚本执行 `security find-generic-password -ga "Chrome"` 提取浏览器主密钥（`masterpass-chrome`），并回读用户目录 `Keychains/login.keychain-db`。
  2. 调用脚本内自定义函数 `mkdir`、`isDir`、`readfile` 与 `repeat with currentItem in fileList` 枚举搜刮 Chrome、Brave、Edge、Vivaldi、Opera、Arc 浏览器数据，以及 Electrum、Exodus、Wasabi、Sparrow、Atomic 加密钱包目录。
  3. 将采集到的全部凭据与钱包文件打包，通过 `curl -X POST` 直连硬编码 IP C2 端点 `hxxp://172[.]94[.]9[.]250` 完成外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **明文单按钮强制弹窗与验密原语**：
  ```applescript
  display dialog "Required Application Helper. Please enter device password to continue." default answer "" with icon imagePath buttons {"Continue"} default button "Continue" with hidden giving up after 150
  ```
  通过 `do shell script` 拼接执行 `dscl . authonly`，并使用 `quoted form of username` 与 `quoted form of password_entered` 防止口令包含特殊字符时引发 shell 语法中断。
* **窃密枚举与外传骨架**：脚本完整明文暴露业务函数 `mkdir`、`isDir`、`readfile` 及 `repeat with currentItem in fileList` 遍历逻辑，结合 `security find-generic-password -ga "Chrome"`、`Keychains/login[.]keychain-db` 及 `curl -X POST` 直连 `hxxp://172[.]94[.]9[.]250` 上传，构成同日多态变形体 `2b528e87` 的完整明文对照基准。
* **压缩包与实体口径说明**：外层归档 `xxx89413.zip` 体积为 `7,626` 字节（SHA-256 `91bd5c7c...`），解包出的唯一明文 AppleScript 实体 `xxx89413` 体积为 `16,590` 字节（SHA-256 前缀 `46730bba...`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为 MalwareBazaar 在野单包实样逆向分析档案；关联父级事件：`[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密`）。
* **真实下载样本**：
  * [MalwareBazaar 样本页面（SHA-256: 91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc）](https://bazaar.abuse.ch/sample/91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc/)
  * 完整 SHA-256：`91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-MacSync-AppleScript_91bd5c7ce5da_91bd5c7ce5da1747e2983a8addb4ffe8c015cc1d80f904a76c861e487e3c64fc.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-MacSync-AppleScript_91bd5c7ce5da1747.zip`
