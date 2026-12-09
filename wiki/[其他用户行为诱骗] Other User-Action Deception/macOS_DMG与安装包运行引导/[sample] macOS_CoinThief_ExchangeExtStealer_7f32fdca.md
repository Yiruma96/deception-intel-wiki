# [sample] macOS_CoinThief_ExchangeExtStealer_7f32fdca（OSX.CoinThief 比特币窃密木马：伪装行情/盗版工具注入恶意浏览器扩展劫持交易所凭据与钱包）

* **攻击类型**：高危权限诱导与凭据窃密 · 伪装工具侧载 + 恶意浏览器扩展注入与全盘敏感目录访问（劫持合法加密货币交易所表单与本地钱包数据）
* **活跃时间与地区**：原文未披露具体活跃起止时间、地理分布及定量感染/损失规模（Objective-See 收录样本，系 macOS 平台最早专门针对加密货币用户的经典窃密木马家族之一，相关家族分析参考 thesafemac）
* **涉事软件与样本**：
  * **伪装载体**：比特币行情工具或盗版/破解软件安装包（归档包名 `CoinThief.zip`，主二进制名 `CoinThief`）
  * **恶意家族**：`CoinThief`（`OSX.CoinThief`）
  * **受害目标浏览器与平台**：Safari、Chrome 浏览器及其扩展目录；历史上针对 Mt.Gox、BTC-e 等加密货币交易所登录页面及本地比特币钱包
  * **载荷形态与签名**：`Mach-O x86_64` 可执行文件（`66,508` 字节 / 约 66.5 KB），无代码签名（`signed = false`，`adhoc = false`，无证书及 Entitlements）
  * **SHA-256 哈希**：
    * 主载荷（`CoinThief`）：`7f32fdcaefee42f93590f9490ab735ac9dfeb22a951ff06d721145baf563d53b`
    * 原始加密归档包（`CoinThief.zip`）：`01dcad8ac313a9c19f417ef4256ffad42bd4750d66df70fab207ab191611e5ef`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/CoinThief_7f32fdcaefee_CoinThief.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/CoinThief_7f32fdcaefee42f9.bin`（另存解包实体：`诱骗类调研wiki/corpus/samples/unpacked/7f32fdcaefee42f9/CoinThief`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装软件投递与接触

* **行为序列与强迫交互**：
  1. 攻击者将 `CoinThief` 打包为比特币行情工具或盗版/破解 Mac 实用工具（归档为 `CoinThief.zip`），通过非官方渠道或软件下载站向加密货币用户分发。
  2. 诱使用户在下载后主动解压并启动该无签名程序。
* **真实诱骗原话 / 界面文案**：本地二进制内未提取到明文弹窗或引导话术，原档案亦未披露具体分发网页的逐字诱导文案。

![阶段 1 实景（同序列真实界面参照）：浏览器伪装系统组件/字体缺失诱导下载恶意安装包的常见前置页面形态（弹窗 `System font required` 诱导点击 `Download font`）](../../assets/samples/macos/ref_lab_chrome_font_required_lure.png)

#### 阶段 2：绕过侧载拦截与脚本/子进程借壳拉起

* **行为序列与强迫交互**：
  1. 实测该 66,508 字节 Mach-O 二进制未携带任何开发者签名或 Entitlements（`signed = false`），运行依赖用户关闭 Gatekeeper 或从非 App Store 渠道手动放行。
  2. 运行时展示看似正常的工具或安装界面掩盖后台动作（同族常见伴随管理员授权或脚本宿主调用以获得写入浏览器目录的权限）。
* **真实诱骗原话 / 界面文案**：本地实样静态未见假密码框或自绘告警文案。

![阶段 2 实景（同序列真实界面参照）：网页引导唤起脚本编辑器（`Do you want to allow this website to open "Script Editor"?`）并诱导执行命令的常见权限跳板序列](../../assets/samples/macos/ref_lab_jamf_reclaim_disk_fda_lure.png)

#### 阶段 3：浏览器配置目录访问与恶意扩展植入

* **行为序列与强迫交互**：
  1. 进程通过 Objective-C `NSTask` 类派生外部子进程或安装器辅助操作。
  2. 调用文件管理方法（`createDirectoryAtPath:withIntermediateDirectories:attributes:error:`、`moveItemAtPath:toPath:error:`、`removeItemAtPath:error:`、`contentsOfDirectoryAtPath:error:`）以及 JSON 读写方法（`dataWithJSONObject:options:error:`、`JSONObjectWithData:options:error:`），遍历并修改用户目录及浏览器扩展配置。
  3. 依据 `CoinThief` 家族公开披露（thesafemac），木马借此向 Safari、Chrome 浏览器扩展目录静默植入恶意扩展文件（在现代 macOS TCC 机制下需获取受保护目录或完全磁盘访问权限）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（同序列真实界面参照）：macOS TCC 受保护目录文件访问授权弹窗（提示 `"TextMate" would like to access files in your Desktop folder.`，含 `Don't Allow` 与 `Allow`）](../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 4：合法交易所表单劫持与钱包凭据外传

* **行为序列与强迫交互**：
  1. 植入后的恶意浏览器扩展无需伪造外部钓鱼域名，直接驻留在用户正常使用的 Safari / Chrome 会话中。
  2. 当受害者访问 Mt.Gox、BTC-e 等合法加密货币交易所或 Web 钱包页面时，扩展在前端拦截登录表单提交、密码凭据及钱包相关数据并外传（注：具体 C2/外传端点未在该 Mach-O 静态字符串中提取到，属家族动态分析参考）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与签名状态**：
  * 本地解包文件 `CoinThief` 体积 `66,508` 字节，文件头 magic 为 `cffaedfe07000001`（Mach-O 64 位 `x86_64` 可执行文件）。
  * 代码签名实测 `signed = false`、`adhoc = false`，`bin_certs` 与 Entitlements 均为空。
* **Objective-C 类与方法引用实测**：
  * 外部进程派生：引用 `_OBJC_CLASS_$_NSTask`。
  * 文件目录创建、搬迁与清理（用于扩展文件部署）：
    * `createDirectoryAtPath:withIntermediateDirectories:attributes:error:`
    * `moveItemAtPath:toPath:error:`
    * `removeItemAtPath:error:`
    * `contentsOfDirectoryAtPath:error:`
  * 浏览器扩展清单与配置 JSON 解析/生成：
    * `dataWithJSONObject:options:error:`
    * `JSONObjectWithData:options:error:`
* **静态与动态边界说明**：`NSTask` 派生、文件目录搬迁及 JSON 读写方法均在本地 Mach-O 符号中直接核验；具体的恶意浏览器扩展载荷内容、交易所登录表单抓取逻辑与外传地址未出现在主二进制明文字符串表中，结合 thesafemac 对 `OSX.CoinThief` 家族的公开分析予以还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页 URL（相关家族行为参考 Objective-See 样本库与 thesafemac 对 `OSX.CoinThief` 的公开分析）。
* **真实下载样本**：
  * **样本池来源**：Objective-See macOS Malware Collection（`CoinThief.zip`，归档密码 `infect3d`）
  * **主载荷 SHA-256**：`7f32fdcaefee42f93590f9490ab735ac9dfeb22a951ff06d721145baf563d53b`
  * **归档包 SHA-256**：`01dcad8ac313a9c19f417ef4256ffad42bd4750d66df70fab207ab191611e5ef`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/CoinThief_7f32fdcaefee_CoinThief.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/CoinThief_7f32fdcaefee42f9.bin`
