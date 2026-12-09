# [事件] Harly木马伪装百九十款Play商店工具前台掩护隐蔽窗口自动订购扣费

* **攻击类型**：金融欺诈 · 恶意订阅木马（Trojan Subscriber）伪装合法工具前台掩护、隐蔽 WebView 自动订购与运营商增值暗扣
* **活跃时间与地区**：2022 年起活跃（Kaspersky 于 2022 年 9 月披露 Harly 家族，并于后续 2023 年同期订阅木马报告中将 Harly 与 Jocker、Fleckpe 并列为 Google Play 订阅木马代表家族） · 泰国、东南亚（马来西亚、印度尼西亚、新加坡）及波兰等全球多地 · Harly 家族潜伏于 Google Play 超 190 款应用，累计下载量逾 480 万次（同源参考报告另披露继承相似模式的新变种 Fleckpe 感染 11 款 Google Play 应用、装机逾 62 万台设备）
* **涉事软件与样本**：
  * **恶意家族**：`Harly` 订阅木马家族（Kaspersky 报告中与 `Jocker` 家族及后续新家族 `Fleckpe` / `Trojan.AndroidOS.Fleckpe` 同属 Google Play 订阅欺诈木马谱系）
  * **Harly 伪装载体与关键机制**：重打包正规手电筒、壁纸与界面美化工具，内嵌加密 SDK 上架 Google Play 骗取用户下载；后台强行校核移动网络代码（MNC）并切换蜂窝移动数据网络，通过隐藏 WebView 注入 JS 自动填号订购、截取短信验证码或静默发起语音确认通话
  * **同源参考报告（Securelist 109643）披露的关联订阅木马 Fleckpe（`Trojan.AndroidOS.Fleckpe`）样本与 C2 IOC**（注：以下包名、MD5 与 C2 由卡巴斯基在同一篇《Subscription Trojans on Google Play》分析中列为 Fleckpe 家族样本，与 Harly 同属 Play 商店订阅木马集群）：
    * **关联应用包名（11 款照片编辑与壁纸类应用）**：`com.impressionism.prozs.app`、`com.picture.pictureframe`、`com.beauty.slimming.pro`、`com.beauty.camera.plus.photoeditor`、`com.microclip.vodeoeditor`、`com.gif.camera.editor`、`com.apps.camera.photos`、`com.toolbox.photoeditor`、`com.hd.h4ks.wallpaper`、`com.draw.graffiti`、`com.urox.opixe.nightcamreapro`
    * **关联 MD5 哈希（22 组）**：`F671A685FC47B83488871AE41A52BF4C`、`5CE7D0A72B1BD805C79C5FE3A48E66C2`、`D39B472B0974DF19E5EFBDA4C629E4D5`、`175C59C0F9FAB032DDE32C7D5BEEDE11`、`101500CD421566690744558AF3F0B8CC`、`7F391B24D83CEE69672618105F8167E1`、`F3ECF39BB0296AC37C7F35EE4C6EDDBC`、`E92FF47D733E2E964106EDC06F6B758A`、`B66D77370F522C6D640C54DA2D11735E`、`3D0A18503C4EF830E2D3FBE43ECBE811`、`1879C233599E7F2634EF8D5041001D40`、`C5DD2EA5B1A292129D4ECFBEB09343C4`、`DD16BD0CB8F30B2F6DAAC91AF4D350BE`、`2B6B1F7B220C69D37A413B0C448AA56A`、`AA1CEC619BF65972D220904130AED3D9`、`0BEEC878FF2645778472B97C1F8B4113`、`40C451061507D996C0AB8A233BD99FF8`、`37162C08587F5C3009AFCEEC3EFA43EB`、`BDBBF20B3866C781F7F9D4F1C2B5F2D3`、`063093EB8F8748C126A6AD3E31C9E6FE`、`8095C11E404A3E701E13A6220D0623B9`、`ECDC4606901ABD9BB0B160197EFE39B7`
    * **关联 C2 服务器**：`http://ac.iprocam[.]xyz`、`http://ad.iprocam[.]xyz`、`http://ap.iprocam[.]xyz`、`http://b7.photoeffect[.]xyz`、`http://ba3.photoeffect[.]xyz`、`http://f0.photoeffect[.]xyz`、`http://m11.slimedit[.]live`、`http://m12.slimedit[.]live`、`http://m13.slimedit[.]live`、`http://ba.beautycam[.]xyz`、`http://f6.beautycam[.]xyz`、`http://f8a.beautycam[.]xyz`、`http://ae.mveditor[.]xyz`、`http://b8c.mveditor[.]xyz`、`http://d3.mveditor[.]xyz`、`http://fa.gifcam[.]xyz`、`http://fb.gifcam[.]xyz`、`http://fl.gifcam[.]xyz`、`http://a.hdmodecam[.]live`、`http://b.hdmodecam[.]live`、`http://l.hdmodecam[.]live`、`http://vd.toobox[.]online`、`http://ve.toobox[.]online`、`http://vt.toobox[.]online`、`http://54.245.21[.]104`、`http://t1.twmills[.]xyz`、`http://t2.twmills[.]xyz`、`http://t3.twmills[.]xyz`、`http://api.odskguo[.]xyz`、`http://gbcf.odskguo[.]xyz`、`http://track.odskguo[.]xyz`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（重打包正规实用工具上架官方商店）

* **行为序列与强迫交互**：
  1. 攻击者选取市场上正常的手电筒、手机壁纸包、照片美化编辑等刚需实用工具进行反编译重打包，将加密恶意 SDK 植入应用安装包中。
  2. 涉事应用随后通过官方商店审核并批量上架 Google Play（Harly 家族涉及超 190 款应用），借助正常应用外观与刚需搜索词骗取逾 480 万次用户下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露商店页面具体广告文案；涉事应用以外观无害的正规手电筒、壁纸及修图工具形态诱导受害者安装。

#### 阶段 2：端内前台正常功能掩护与通信网络校验切换

* **行为序列与强迫交互**：
  1. 受害者首次启动应用后，前台界面完整保留并运行真实的照明、壁纸设置或照片编辑功能，使受害者完全误以为其为正常工具软件并放松戒备。
  2. 应用在常规交互流程中诱导用户授予基础通信权限（及同源订阅木马常用的通知读取权限等）。
  3. 与此同时，后台恶意模块加载加密载荷、收集受感染设备的国家代码（MCC）与移动网络代码（MNC）上报至 C2 服务器识别所属国家与运营商，并强制将设备网络连接切换至蜂窝移动数据网络，为后续运营商页面自动鉴权与计费创造条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗文案；施害方通过真实可用的手电筒/壁纸前台界面对用户形成功能性掩护。

#### 阶段 3：隐蔽 WebView 窗口加载计费页与 JS 自动订购

* **行为序列与强迫交互**：
  1. 恶意模块从 C2 服务器获取针对特定国家运营商的付费订阅页面地址。
  2. 木马在用户完全看不见的后台隐藏 `WebView` 窗口中静默打开该运营商增值计费页面。
  3. 后台向隐藏 `WebView` 注入 JavaScript 脚本，自动填写受害者手机号并模拟点击页面上的订阅/确认按钮，发起高额增值业务订购请求。
* **真实诱骗原话 / 界面文案**：本阶段完全在后台不可见 WebView 窗口静默完成，前端无任何可见提示语或交互界面呈现给受害者。

#### 阶段 4：自动截填短信验证码或静默语音确认扣费

* **行为序列与强迫交互**：
  1. 当运营商订阅流程要求输入短信验证码确认时，木马在后台自动截取短信或系统通知中的一次性确认码，并将其自动填入隐藏 WebView 的验证框完成扣费。
  2. 若运营商计费流程需通过语音通话进行确认，Harly 木马则静默拨打确认电话完成订购闭环。
  3. 受害者在整个过程中继续正常使用手电筒或美化工具，直至后续查询话费账单时才发现已被扣取从未主动购买的高额增值服务费用，且极难追溯扣费源头。
* **真实诱骗原话 / 界面文案**：本阶段为静默拦截验证并完成自动扣费，无前端诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密 SDK 与 Native 层隐匿演进**：
  * **Harly 家族对抗特征**：通过重打包正规工具保留完整前端功能、加密嵌入恶意 SDK 并检测 MNC 强制切至蜂窝移动网络，结合不可见 WebView 注入 JS 自动填号点击及静默拨打语音确认电话，绕过商店静态检测与用户前台感知。
  * **Play 商店订阅木马演进路线（卡巴斯基同源技术分析）**：以 Jocker、Harly 为代表的订阅木马持续向底层原生库演化（如后续变种 Fleckpe 在启动时加载重度混淆的 Native 库 Dropper 从应用 `assets` 解密运行载荷，并进一步将核心订阅逻辑下沉至 Native 方法中，仅保留上层作为拦截通知与渲染不可见网页的桥接层，同时在代码内硬编码泰国 MCC/MNC 测试值），以此大幅提升安全分析与商店自动化审查难度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Securelist: Trojan Subscribers Harly & Fleckpe on Google Play](https://securelist.com/fleckpe-a-new-family-of-trojan-subscribers-on-google-play/109643)
