# [事件] 恶意mobileconfig配置描述文件iXintpwn与假越狱描述文件锁死移除开关劫持DNS案

* **攻击类型**：配置描述文件诱骗安装与权限锁定（MIMIC：macOS/iOS 恶意注入配置 × 不可移除 Web Clip 轰炸 × DNS/凭证钓鱼劫持）
* **活跃时间与地区**：2016 年（`iXintpwn`）→ 2018 年（`Roaming Mantis` iOS 描述文件钓鱼）→ 2019 年（`DNS Hijacking` 与 `Fake checkra1n`，其中 2019 年 9 月 Pastebin 出现同类 DNS 劫持描述文件）→ 2020 年（Kaspersky 于 Objective by the Sea v3.0 公开披露） · 日本及全球 macOS / iOS 用户 · Kaspersky 共采集分析 400+ 份可疑配置描述文件：其中 **17.7%** 为不可移除描述文件、**70.6%** 包含可疑 Web Clip、**55.0%** 包含不可移除 Web Clip
* **涉事软件与样本**：
  * **统称与核心载体**：**MIMIC**（*macOS and iOS Maliciously Injected Configuration*），载体为 Apple XML 配置描述文件（`.mobileconfig`，兼容 macOS / iOS / tvOS）
  * **典型在野家族与案例**：
    * `iXintpwn`（别名 `YJSNPI`，2016，日本恶意软件作者制作的恶作剧型 Web Clip 轰炸描述文件）
    * `Roaming Mantis`（2018，短信钓鱼 + DNS 篡改团伙；Android 端投递 `MoqHao`，iOS 端下发 `Content-Type: application/pkcs7-signature` 注册描述文件，含固定参数 `secret=dhasdjh5521673hghdsah`）
    * `DNS Hijacking`（2019，由 AIRO 发现的针对 macOS 的 DNS 劫持与中间人广告软件，Pastebin 亦出现同类公开样本 `pastebin.com/buSusMXg`）
    * `Fake checkra1n`（2019，仿冒知名越狱工具 `checkra1n` 的诱导广告描述文件）
  * **高危配置键与滥用主题**：`PayloadRemovalDisallowed = true`、`IsRemovable = false`、`PayloadType = com.apple.webClip.manage`、`Proxies` / `DNS` / `VPN` / `PayloadContent` 外链 URL；在野 400+ 样本高频用于色情交友网站引流、游戏作弊工具、模拟器及绕过 App Store 侧载 `.ipa` 的中国赌博类应用

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多主题钓鱼入口与伪装下载引流

* **行为序列与强迫交互**：
  1. 针对普通苹果设备用户难以分辨合法与恶意 `.mobileconfig` 的认知盲区，攻击者搭建高仿诱饵页或通过短信钓鱼分发描述文件：
     * **`Fake checkra1n` 案例**：构建精良仿冒知名越狱工具 `checkra1n` 的网站，以一键越狱名义向访客提供恶意配置描述文件。
     * **`iXintpwn`（`YJSNPI`）案例**：通过恶作剧/趣味工具传播路径诱导日本等地苹果用户下载包含海量 Web Clip 的配置文件。
     * **`Roaming Mantis` 案例**：通过 SMS 钓鱼短信与 DNS 篡改将受害者引导至恶意落地页，识别到 iOS 设备后下发携带 `application/pkcs7-signature` 类型的注册型配置描述文件（Android 访客则被导流至 `MoqHao` 木马）。
     * **其他 400+ 样本常见诱饵**：色情与交友站点、非官方游戏作弊器、模拟器，以及伪装通道分发绕过 App Store 的 `.ipa` 赌博应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导在系统设置中手动批准安装 `.mobileconfig`

* **行为序列与强迫交互**：
  1. 受害者点击下载描述文件后，系统提示需进入 macOS「系统偏好设置 → 描述文件（Profiles）」或 iOS「设置」手工确认安装。
  2. 由于安装预览界面难以直观揭示 XML 内部包含的数百个 Web Clip、隐蔽 DNS 代理或防删除标志，受害者在网页流程引导下连续确认并批准安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：锁死移除开关与植入不可删桌面图标 / 虚假交互界面

* **行为序列与强迫交互**：
  1. **防卸载锁权**：在 `iXintpwn` 等样本中，描述文件在根级启用 `PayloadRemovalDisallowed = true` 阻止用户常规移除整个配置描述文件，同时在 Web Clip 载荷内将 `IsRemovable` 设为 `false`，令生成的桌面快捷方式图标无法通过常规长按删除。
  2. **Web Clip 轰炸（`iXintpwn`）**：安装后在受害设备主屏幕一次性生成大量不可删除的 Web Clip 图标（报告探讨其单次注入规模接近上限 999 个），严重干扰正常操作。
  3. **伪造进度诱导（`Fake checkra1n`）**：安装并打开假越狱 Web Clip 界面后，先向受害者持续滚动显示伪造的越狱执行进度信息以维持可信度，随即弹出广告窗口诱导前往 App Store 安装推广应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Fake checkra1n 伪造应用界面）】**
> * 假越狱界面向受害者展示类似「越狱正在进行中（`"jailbreak is processing..."`）」的伪造进度提示，随后弹出推广广告窗口引导用户前往 App Store 安装指定应用。

#### 阶段 4：设备指纹回传、301 钓鱼跳转、DNS 中间人劫持与灰产变现

* **行为序列与强迫交互**：
  1. **`Roaming Mantis` iOS 凭据窃取链**：恶意注册描述文件安装完成后，自动向攻击者控制端点以 `POST` 方式提交目标设备的属性信息（`DeviceAttributes`）；服务端随即返回 HTTP `301` 重定向将受害者导向高仿钓鱼网站，从而同步获取设备标识、账号密码及双因素认证（2FA）验证码。
  2. **macOS DNS 劫持与中间人（AIRO 披露案例）**：恶意 `.mobileconfig` 篡改系统 DNS、代理或 VPN 设置，将目标设备流量导向攻击者控制的服务器实施中间人（MitM）拦截与广告欺诈。
  3. **持续广告与非法应用分发**：其余大量可疑 Web Clip 长期驻留桌面，点击后持续触发 AdSense 弹窗广告、跳转色情交友页，或引导下载非官方作弊工具、模拟器及绕过 App Store 审核的 `.ipa` 赌博应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高危 XML 载荷与结构判别指标**：Kaspersky 指出，攻击者可为恶意描述文件附加签名，因此**仅检查证书签名不足以判定安全性**，必须结合文件体积与内部 Property List（plist）内容综合审计：
  * **Web Clip 轰炸特征**：单个 `.mobileconfig` 文件体积明显偏大（`>= 200 KB`）且内部包含大量 `PayloadType = com.apple.webClip.manage` 载荷时，极可能为类似 `iXintpwn` 的图标轰炸样本。
  * **移除锁定特征**：静态检出 `PayloadRemovalDisallowed = true` 或 Web Clip 字段 `IsRemovable = false`（在采集的 400+ 样本中分别占 17.7% 与 55.0%）。
  * **流量劫持与钓鱼特征**：配置文件包含 `Proxies`、`DNS` 或 `VPN` 设置时存在 MitM 风险；包含外链 `PayloadContent` URL 或自动 `POST DeviceAttributes` 的注册载荷（如携带 `secret=dhasdjh5521673hghdsah`）时需高度警惕钓鱼跳转与信息外泄。
* **清除与防御缓解要点**：避免安装任何来源不明的配置描述文件；若设备已误装受锁定描述文件，iOS 端可借助官方工具 `Apple Configurator` 执行强制清理，macOS 端应通过「系统偏好设置 → 描述文件（Profiles）」核查并移除异常项。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mimic in Configuration: Malicious macOS and iOS mobileconfig Profiles in the Wild (iXintpwn & Fake checkra1n) - Kaspersky OBTS v3](https://objectivebythesea.org/v3/talks/OBTS_v3_mNiseki_sIshimaru.pdf)
