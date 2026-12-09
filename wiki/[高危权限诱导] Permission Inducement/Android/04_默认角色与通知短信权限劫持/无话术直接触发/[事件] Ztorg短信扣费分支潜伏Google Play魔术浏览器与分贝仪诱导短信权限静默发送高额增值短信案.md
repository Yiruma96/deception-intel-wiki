# [事件] Ztorg短信扣费分支潜伏Google Play魔术浏览器与分贝仪诱导短信权限静默发送高额增值短信案

* **攻击类型**：高危权限诱导 · 官方应用商店实用工具伪装投递 + 短信收发权限滥用（静默发送高额增值短信与拦截删信）+ WAP 计费网页点击劫持（Clickjacking）与无障碍静默装机分支
* **活跃时间与地区**：2017 年 4 月 – 2017 年 6 月（Ztorg 家族自 2016 年 9 月起持续活跃于 Google Play） · 全球多国（按 SIM 卡 IMSI 前 5 位 MCC/MNC 精准定向各国运营商，报告中具体示例涵盖俄罗斯 MCC `250`） · `Magic Browser` 安装量超 50,000 次、`Noise Detector` 安装量超 10,000 次（两款合计超 60,000 次安装）；同期关联的 `Money Converter`（2017 年 4 月）安装量亦超 10,000 次
* **涉事软件与样本**：
  * **涉事应用与开发者**：
    * `Magic Browser`（包名 `magic.browsers.barebones`，开发者 `Mishwing`，2017 年 5 月 15 日上架 Google Play，安装 50,000+）
    * `Noise Detector`（包名 `com.apps.noise.detector`，开发者 `FredRee Junky`，2017 年 5 月 20 日上架洁净初版，后通过分阶段更新植入恶意模块，安装 10,000+）
    * `Money Converter`（Ztorg 同系列无障碍分支，开发者 `GoodView Studio`，2017 年 4 月上架 Google Play，安装 10,000+）
  * **恶意家族与分类**：`Trojan-SMS.AndroidOS.Ztorg.a`（Ztorg 家族非 Root 短信扣费分支）
  * **C2 与分发基础设施**：`c.phaishey.com`（路径 `/ft/x<MCC>_c.txt`、`/ft/x<MCC><MNC>_0.txt`）、`down.rbksbtmk.com`、`global.621.co`、含 `/subscribe/api/` 的 WAP 订阅接口
  * **高危权限与敏感行为**：`SEND_SMS`、`RECEIVE_SMS` / `READ_SMS`（删除全部入站短信）、修改设备静音模式、`BIND_ACCESSIBILITY_SERVICE`（`Money Converter` 关联分支）
  * **样本哈希**：
    * 报告披露 MD5：`F1EC3B4AD740B422EC33246C51E4782F`、`E448EF7470D1155B19D3CAC2E013CA0F`、`55366B684CE62AB7954C74269868CD91`、`A44A9811DB4F7D39CAC0765A5E1621AC`、`1142C1D53E4FBCEFC5CCD7A6F5DC7177`
    * 关联本地实样 `Money Converter` SHA-256：`364a50a23c2b11cd2007d7ee079fce5899c47f3c511b70933e0893cf2bcd21fc`（本地样本：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ztorg_364a50a23c2b11cd.apk`）

---

### 攻击链路完整还原

#### 阶段 1：接触与引流（Google Play 正常工具上架与分阶段投毒更新）

* **行为序列与强迫交互**：
  1. Ztorg 运营者此前自 2016 年 9 月起长期通过 Google Play 分发携带提权漏洞的 Root 木马。2017 年 5 月起，团伙切换为低噪音变现路径：一方面于 5 月 15 日直接上传伪装成轻量移动浏览器的 `Magic Browser`（`magic.browsers.barebones`）测试商店审核边界（累计超 50,000 次安装）；另一方面在 5 月 20 日先行上传完全洁净的声学分贝测量工具 `Noise Detector`（`com.apps.noise.detector`）建立信誉。
  2. `Noise Detector` 上架几天后先推送一版洁净更新，随后上传了包含加密 Ztorg 载荷（隐藏于安装包 `assets/girl.png` 文件内，但尚未加入解密执行逻辑）的版本，并在次日再度推送更新，正式植入 `Trojan-SMS` 短信扣费模块（累计超 10,000 次安装）。
  3. 此前于 2017 年 4 月，同一团伙还曾上架伪装为汇率换算工具的 `Money Converter`（累计超 10,000 次安装），以独立应用形式携带 Ztorg 无障碍自动点击模块。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店应用介绍诱骗文案（`Magic Browser` 与 `Noise Detector` 商店页实录）】**
> * `Magic Browser` 商店页简介：`"Magic Browser An ultra-fast, simple and practical mobile browser, integrated with the speed kernel, the safety province traffic, the time saving, the browsing of the web page is smoother."`（“Magic Browser 是一款超快、简单且实用的移动浏览器，集成极速内核，安全省流量，省时且网页浏览更流畅。”）
> * `Noise Detector` 商店页简介：`"This is a measure of the surrounding environment noise, decibel software. With this gadget, you can easily measure the noise level of the current environment, easy to use, easy to use. When the surrounding environment of the decibel value is too high, will have a psychological and physical hazards, noise on the hearing function will be detrimental, so for you and your family's physical and mental health, and quickly start action!"`（“这是一款测量周围环境噪音的分贝软件。使用此小工具，您可轻松测量当前环境噪音水平，操作简单。当周围环境分贝值过高时，会对心理和生理造成危害……为了您和家人的身心健康，请立即行动！”）

![阶段 1 实景（报告原图）：Google Play 商店页面上的 Ztorg 伪装应用 Magic Browser（magic.browsers.barebones），显示 182 条评价与 4.4 评分](../../../../assets/report_screenshots/p1_perm/securelist-com-d5992913bb_57298e81.png)

![阶段 1 实景（报告原图）：Google Play 商店页面上的 Ztorg 伪装应用 Noise Detector（com.apps.noise.detector），附带分贝仪功能截图](../../../../assets/report_screenshots/p1_perm/securelist-com-d5992913bb_66070912.png)

---

#### 阶段 2：诱导进入与权限授权（正常工具体验掩护与无障碍隐私恐吓引导）

* **行为序列与强迫交互**：
  1. 受害者从 Google Play 下载并启动 `Magic Browser` 或 `Noise Detector` 后，可正常使用网页搜索与分贝测量界面；木马在启动后先静默潜伏等待 **10 分钟**，避免在商店动态沙箱短时检测期暴露网络请求。
  2. 在 `Magic Browser`、`Noise Detector` 路径中，应用诱导用户授予发送短信、读取/管理短信及读取设备/SIM 卡信息权限；在同家族无障碍分支 `Money Converter`（`364a50a2`）中，应用则先弹出系统权限审查页索要通讯录、文件媒体、相机与电话权限，并展示正常货币换算界面（`Currency` / `Euro Member Countries (EUR)`），待用户点击设置页或触发 `UponGuideActivity` 时，直接弹出拼写故意混淆（三连 `c` 的 `Acccessibility`）的隐私防泄漏恐吓文案，诱导用户开启无障碍服务，并配合 `OpenAccessReceiver` 广播接收器监听状态。
* **真实诱骗原话 / 界面文案**：

> **【本地实样界面文案（Ztorg 关联分支 `Money Converter` `364a50a2` 端内诱导页）】**
> * `UponGuideActivity` 恐吓诱导文案：`"Please open the Acccessibility on, protect your information not to be leaked, not to be stolen, to prevent others from spying on your privacy."`（“请开启无障碍（拼写故意写作 Acccessibility），保护您的信息不被泄露、不被窃取，防止他人窥探您的隐私。”）

![阶段 2 实景（本机实拍）：Ztorg 关联样本 Money Converter（364a50a2）真机 UTG 流转，展示权限列表、货币换算界面及 UponGuideActivity 恐吓诱导开启无障碍服务](../../../../assets/samples/android/364a50a23c2b_utg_storyboard.png)

---

#### 阶段 3：静默潜伏与运营商精细化识别（IMSI 归属地回传与指令拉取）

* **行为序列与强迫交互**：
  1. 等待 10 分钟倒计时结束后，木马提取受害者 SIM 卡 IMSI（国际移动用户识别码）中的前 3 位 MCC（移动国家代码）与前 5 位 MCC+MNC（移动网络代码），分两步向 C2 服务器 `c.phaishey.com` 发起 HTTP GET 请求以精准匹配受害者所在国家及移动运营商的计费通道。
  2. 第一次请求发送 MCC（例如俄罗斯 `250`：`GET c.phaishey.com/ft/x250_c.txt`）；若服务器返回有效数据，随即发起第二次请求上传 MCC+MNC（例如 `GET c.phaishey.com/ft/x25001_0.txt`）。
  3. C2 返回一个加密 JSON 配置文件，内含一组 `offers` 列表，每条记录均带有一个 `url` 字符串字段（既可能是广告推广链接，也可能是触发短信发送或 WAP 计费订阅的指令）。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段面向受害者的额外界面文案；全部 IMSI 回传与配置拉取均在后台静默完成。

---

#### 阶段 4：静默发送高额增值短信、WAP 点击劫持与静音删信隐匿（收割与反察觉）

* **行为序列与强迫交互**：
  1. **高额增值短信静默外发**：木马通过自建类解析 C2 返回 JSON 中的 `url` 字段。若该字段包含 `"SMS"` 子串，木马立即向指令指定的特服短号码静默发送指定内容的付费订阅短信。为兼容不同 Android 版本与厂商设备，`Magic Browser` 在代码中的 **11 个不同位置** 均植入了短信发送调用逻辑（另有一变体尝试通过 `am` 命令触发发送）。
  2. **WAP 计费网页点击劫持（Clickjacking）**：在非 Google Play 渠道分发的同源 Ztorg 模块中，木马还会按受害者所在国家的 MCC 从远端拉取定制 JavaScript 文件（内含针对计费确认页 Advice of Charge 的 `getAocPage` 函数）或访问含 `/subscribe/api/` 的接口，自动在后台加载运营商 WAP 计费页面并模拟点击订阅，持续扣取手机话费。
  3. **静音与删光入站确认短信**：在收到发送短信或访问计费链接的指令后，木马会**立即关闭设备提示音（静音）**，并**自动删除所有入站短信**，使受害者无法看到运营商下发的扣费确认、订购成功通知与账单提醒，在无感知状态下持续蒙受资费损失。
  4. **无障碍分支静默装机**：同期 `Money Converter` 等无障碍分支则利用无障碍服务在 Google Play 商店页面自动模拟点击“安装”甚至“购买”按钮，在无用户交互的情况下静默安装与激活推广应用。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段针对受害者的弹出话术；攻击核心在于通过关闭设备声音与静默删除入站扣费短信阻断受害者感知。

---

### 真实样本静态逆向与代码对抗特征

1. **两步 IMSI 运营商指纹请求格式（Securelist）**：
   * 首次探测国家码 MCC（前 3 位）：`GET c.phaishey.com/ft/x250_c.txt`
   * 二次探测运营商码 MCC+MNC（前 5 位）：`GET c.phaishey.com/ft/x25001_0.txt`
2. **C2 下发推广/任务 JSON 载荷实样（Securelist）**：

```json
{"icon":"http://down.rbksbtmk.com/pic/four-dault-06.jpg","id":"-1","name":"Brower","result":1,"status":1,"url":"http://global.621.co/trace?offer_id=111049&aff_id=100414&type=1"}
```

3. **多形态对抗与隐藏机制**：
   * **多位置冗余发信**：`Magic Browser` 在 DEX 代码的 11 个不同位置实现短信发送路径，部分变体甚至通过拼接 `am` 命令行尝试绕过常规短信接口限制，并以解析网页加载错误回调的方式隐蔽初始化发信逻辑。
   * **图像伪装加密载荷**：`Noise Detector` 在 `assets/girl.png` 中隐藏加密的完整 Ztorg 木马文件，待后续版本时机成熟再注入解密触发代码，以此实现“洁净初版过审 → 分批灰度投毒”。
   * **拼写变形与广播触发**：关联样本 `Money Converter`（`364a50a2`）将诱导文案中的 `Accessibility` 故意拼写为三连 `c` 的 `"Acccessibility"` 以规避简单字符串关键字查杀，并利用 `OpenAccessReceiver` 广播触发无障碍诱导页面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ztorg on Google Play: From Rooting to Silent Premium SMS Trojan](https://securelist.com/ztorg-from-rooting-to-sms/78775)
* **真实下载样本**：
  * SHA-256 `364a50a23c2b11cd2007d7ee079fce5899c47f3c511b70933e0893cf2bcd21fc`（Ztorg 关联样本 `Money Converter`）：本地总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ztorg_364a50a23c2b11cd.apk`（[MalwareBazaar 检索](https://bazaar.abuse.ch/sample/364a50a23c2b11cd2007d7ee079fce5899c47f3c511b70933e0893cf2bcd21fc/)）
