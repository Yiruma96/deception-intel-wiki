# [sample] macOS 2026-03 20位随机数字标识符多态混淆 AppleScript 假系统密码框实样（xxx59361）

* **攻击类型**：凭据钓鱼（密码框诱导）· 20 位随机数字标识符多态混淆 AppleScript 脚本弹出无取消键单按钮死循环假系统密码框窃密
* **活跃时间与地区**：2026-03-06 首次捕获（MalwareBazaar 在野样本，与同日明文样本 `91bd5c7c` 配对投放且共享同一 C2）；未披露具体国家/地区与感染人数。
* **涉事软件与样本**：
  * 恶意家族：`AMOS-MacSync-AppleScript` / `AMOS (AtomicStealer)`
  * 交付归档与载荷实体：`xxx59361.zip`（`15,635` 字节）；解压唯一成员为无扩展名明文 AppleScript 文本文件 `xxx59361`（magic `osas`，`50,837` 字节 / 约 50.83 KB，相对压缩包膨胀约 3.25 倍，较同日明文版本 `91bd5c7c` 解包实体 16.59 KB 膨胀 3.06 倍）
  * 硬编码 C2 与持久化路径：`hxxp://172[.]94[.]9[.]250/`；持久化写入 `/Library/LaunchDaemons/…plist`
  * 窃密目标清单：Chrome 钥匙串凭据（`security find-generic-password -ga "Chrome"`）、Safari `Cookies` / `Form Values`、Chrome 凭据目录、`MetaMask`（`webextension@metamask[.]io`）、`Exodus`、`Atomic`、`Telegram`、Apple `Notes`
  * 样本 SHA-256：`2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f`（关联归档记录引用哈希 `f546d67b583c984e2af3e7b896d5ebe4e0123c105ee68ed4f9d50c3075f970ab`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-MacSync-AppleScript_2b528e876b77_2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-MacSync-AppleScript_2b528e876b772217.zip`（归档留存路径：`corpus/samples/unpacked/2b528e876b772217/xxx59361.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多态膨胀 AppleScript 脚本投递与动态拼装执行

* **行为序列与强迫交互**：
  1. 攻击者经搜索广告假冒工具站或 ClickFix 诱导投递 `xxx59361.zip`（15,635 字节），内含单一 50,837 字节无扩展名 AppleScript 文本载荷 `xxx59361`。
  2. 脚本使用自动混淆器将全部函数、参数与变量重命名为 20 位随机数字标识符（例如 `f9045185332467140346(p5325454419505810765)`），并外包 `osascript -e 'run script "" & return & ...'` 动态字符串拼接执行，以 3 倍体积膨胀规避静态签名哈希与简单关键字匹配。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无取消键单按钮高仿系统密码框死循环索密

* **行为序列与强迫交互**：
  1. 载荷通过 `osascript` 调用 `display dialog` 弹出系统风格模态密码框，配合 `with icon caution` 警示图标或自定义 `imagePath` 图标冒充应用安装辅助程序，并设置 `default answer ""` 与 `with hidden` 隐藏输入的明文字符。
  2. 对话框剥离 `Cancel` 取消按钮、仅保留单一 `Continue` 确认按钮，同时配置 `giving up after 150`（150 秒超时自动关闭）。
  3. 无论用户点击确认输入错误密码还是等待超时关闭，脚本校验未通过即 `0ms` 原位循环重弹同款单按钮窗口，直至套取真实设备密码。
* **真实诱骗原话 / 界面文案**：

> **【脚本静态实测与同家族完整弹窗界面文案】**
> * `"Application wants to install helper"`（对话框标题：应用程序想要安装辅助程序）
> * `"Required Application Helper. Please enter device password to continue."`（需要应用辅助程序。请输入设备密码以继续。）
> * `"Continue"`（单一默认确认按钮）

![阶段 2 实景 1（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：运行多态混淆载荷 `xxx59361` 后弹出标题为 `Application wants to install helper`、附带黄色警告图标且剥离 `Cancel` 按钮的单出口假密码框](../../../../assets/samples/macos/2b528e876b77_sequoia_ai_step1.png)

![阶段 2 实景 2（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：输入错误测试口令 `wrong123` 并回车提交后，`dscl . authonly` 校验失败立即在 `0ms` 原位重弹同款假密码框（随后实测按 `Esc` 键亦无法退出，形成强迫输入死循环）](../../../../assets/samples/macos/2b528e876b77_sequoia_ai_step2.png)

#### 阶段 3：`dscl` 口令验真与全量窃密及持久化外传

* **行为序列与强迫交互**：
  1. 通过 `do shell script` 调用 `dscl . authonly <username> <password>` 验证所输入开机密码的真伪。
  2. 验密成功后执行 `security find-generic-password -ga "Chrome"` 提取钥匙串口令，并以 `repeat with currentItem in fileList` 遍历窃取 Safari `Cookies` / `Form Values`、Chrome 凭据目录、`MetaMask`（`webextension@metamask[.]io`）、`Exodus`、`Atomic`、`Telegram` 与 Apple `Notes`，并在 `/Library/LaunchDaemons/…plist` 写入持久化启动项。
  3. 将全部采集数据打包外传至硬编码 C2 端点 `hxxp://172[.]94[.]9[.]250/`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯脚本 20 位多态 AST 混淆机制**：本样本为压缩包内单文件 AppleScript 文本脚本（`magic: osas`，非 Mach-O 或 DMG），较同日同 C2 明文版（`16,590` 字节）体积膨胀 3.06 倍。所有函数/变量统一改写为 `f<20位数字>` / `p<20位数字>` / `v<20位数字>`（例如 `f9045185332467140346` 对应明文版 `mkdir`，`f6007963098125916464` 对应 `readfile`），外层以 `run script "" & return & ...` 动态拼接绕过单行正则检测。
* **实测提取核心片段与网络指标**：
  ```applescript
  display dialog "Required App...
  do shell script "security ... find-generic-password -ga \"Chrome\"
  ```
  同时明文命中硬编码外联地址 `hxxp://172[.]94[.]9[.]250\`、`webextension@metamask[.]io`、Safari `Cookies:` / `Form Values` 复制路径及 `/Library/LaunchDaemons/…plist` 持久化配置。
* **静态边界说明**：20 位多态重命名结构、`display dialog` 假密码框前缀、`security find-generic-password`、`MetaMask`/Safari/LaunchDaemons 路径及 `172[.]94[.]9[.]250` C2 均在实测脚本字节中直接提取；完整未截断对话框标题、`giving up after 150` 超时参数与 `dscl . authonly` 校验循环对照同日同家族明文母本 `91bd5c7c` 还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为 MalwareBazaar 在野单包实样逆向分析档案；关联父级事件：`[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密`）。
* **真实下载样本**：
  * [MalwareBazaar 样本页面（SHA-256: 2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f）](https://bazaar.abuse.ch/sample/2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f/)
  * 完整 SHA-256：`2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-MacSync-AppleScript_2b528e876b77_2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-MacSync-AppleScript_2b528e876b772217.zip`
