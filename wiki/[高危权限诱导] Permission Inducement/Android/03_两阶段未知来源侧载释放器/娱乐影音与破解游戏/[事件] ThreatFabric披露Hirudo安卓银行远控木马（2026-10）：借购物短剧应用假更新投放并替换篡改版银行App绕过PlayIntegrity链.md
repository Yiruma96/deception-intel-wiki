# [事件] ThreatFabric披露Hirudo安卓银行远控木马（2026-10）：借购物短剧应用假更新投放并替换篡改版银行App绕过PlayIntegrity链

* **攻击类型**：侧载安装与高危权限诱导 · 双应用投放安卓银行远控木马（应用内假更新、透明假结账覆盖、篡改版银行应用替换与完整性校验绕过）
* **活跃时间与地区**：2026年6月起留存推广落地页、2026年8月后台暴露数千条凭据与设备记录、2026年10月部分分发链路仍在线，2026年10月14日由 ThreatFabric 公开披露 · 银行应用替换核心针对印尼（7家银行共8款应用），代码内置 42 款金融应用清单覆盖中国、印度、墨西哥、摩洛哥与泰国，配套假结账页内置马来西亚银行与钱包品牌（支持 8 种语言本地化）
* **涉事软件与样本**：家族名 `Hirudo`；伪装诱饵释放器包括购物应用 `Shopora`（`com.agbbh.kjdrttt`，SHA-256: `f796eb9ecf516e4f1fafcf89200d9f7d8ddd234f705e63f1bc8fc3ef583f0248`）、成人视频 `1V1 X` / `1v1 vip`（`com.onev.vip`，`0097a0406be20544e98e981075427f40789db40fe4a53b1b4523383a945328b7`）及短剧应用 `KoiShort`（`com.koishort.app`，`2e45277acfde3fb704179476b08f428f66a03670bbdbf2e8ec79c0b0333c009b`）与 `ZoyaTV`（`com.zoyatv.app`，`d51f2bd7ffb49c224d8eaec2c8ca1c8ab9fce2fd5fdceea01eb54296c2f47b4d`）；二阶段 RAT 样本含 `com.zk7qpx.mv9wlt`（`425cd7072b5e9386ac94e97fe272980b6ef36240df6b5d77b371ab7378004c83`）与 `com.r9nkvx.qw2mpl`（`b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99`）；基础设施依托 Amazon CloudFront 多条分发路径、OpenInstall 与 Meta Pixel 归因，以及配置与 C2 接口（`www[.]helloharmonyos[.]com`、`jiekou[.]baojingtextile[.]cn`、MQTT/HTTP 节点 `134[.]122[.]153[.]136` 与 Play Integrity 中继 `43[.]225[.]157[.]157:8766`）；涉及未知来源安装、无障碍服务（Accessibility）、通知监听、VPN、WebRTC 投屏、摄像头及短信读取等高危权限。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业广告归因引流与功能完备的伪装诱饵投放

* **行为序列与强迫交互**：
  1. 攻击团伙借助社交媒体广告、OpenInstall 安装归因与 Meta Pixel ID，通过仿冒 Play 商店风格的下载按钮（如 `"1v1 vip"` 页面）及 Amazon CloudFront 节点，大范围投放主题涵盖购物、足球/成人视频、博彩与短剧的伪装应用（`Shopora`、`1V1 X`、`ZoyaTV`、`KoiShort`）。
  2. 诱饵应用通过 WebView 加载真实的或高度逼真的商城与短剧目录（如 SparkShop Mall、KukuTV），在维持正常使用体验的同时在后台拉取活动配置并检测二阶段木马是否已就绪。
* **真实诱骗原话 / 界面文案**：原文提及归档页面使用仿 Play 商店风格的 `"1v1 vip"` 安装按钮，未披露完整落地页长段文案。

#### 阶段 2：应用内“假更新”诱导安装二阶段 RAT 与黑洞 VPN 掩护

* **行为序列与强迫交互**：
  1. 若检测到设备上尚未安装 Hirudo RAT 或其未获得无障碍及通知权限，诱饵应用弹出伪造的应用内“更新”提示，诱导受害者开启第三方来源安装并侧载随附的独立二阶段载荷 APK。
  2. 部分购物类诱饵在安装二阶段载荷期间还会启用“黑洞 VPN（blackhole VPN）”阻断设备 IPv4 流量，以规避安装阶段的在线安全检测。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱饵应用在检测未安装二阶段主体后弹出应用内伪造“更新（update）”提示，诱导受害者安装内嵌的独立恶意载荷包。

![阶段 2 实景（报告原图）：Hirudo 从社交广告引流、伪装应用假更新投放二阶段 RAT 到多面收割的完整攻击链路图](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-c76ee205f5_51bc93cb.png)

#### 阶段 3：诱导无障碍与通知权限授权并建立远控接管

* **行为序列与强迫交互**：
  1. 独立安装的 Hirudo RAT 启动后引导用户授予无障碍服务与通知读取权限，随即全面激活端侧监视与远程接管能力。
  2. 木马支持通过全屏伪造图案解锁覆盖层捕获首次绘制的解锁图案（部分版本还通过无障碍直接读取真实锁屏界面的 PIN、密码与图案），并同步开启 90 天历史短信扫描、前后摄像头采集及基于 WebRTC 的实时屏幕查看。
* **真实诱骗原话 / 界面文案**：原文未披露权限引导页面的逐字文案。

#### 阶段 4：透明假结账页与银行专属提示窃取支付凭据

* **行为序列与强迫交互**：
  1. 当受害者在诱饵商城或短剧应用内触发付款操作时，诱饵通过 Android Intent 将订单信息传递给 Hirudo 主体；主体随即在原订单页面上方渲染透明 WebView 假结账弹窗（按本地化银行或钱包品牌动态定制，覆盖 8 种语言）。
  2. 受害者输入支付 PIN 码后，木马将其回传至后台（`appPayPwd`）并向诱饵应用返回伪造的支付成功结果以掩盖异常；此外，木马还会结合读取到的真实银行应用界面用户名与金额，定向弹出伪造登录密码输入提示（`appPwd`）。
* **真实诱骗原话 / 界面文案**：

> **【假结账覆盖页文案（报告实景截图原话·马来语仿冒 Maybank2u）】**
> * `"Masukkan PIN"`（输入 PIN 码） / `"Maybank2u"` / `"Selamat"`（安全）
> * `"Bayar kepada: TechStore MY Sdn Bhd"`（付款给：TechStore MY Sdn Bhd） / `"Jumlah: RM1250.00"`（金额：RM1250.00）
> * `"Masukkan PIN anda"`（请输入您的 PIN 码）

![阶段 4 实景（报告原图）：Hirudo 仿冒 Maybank2u 透明假结账覆盖界面，覆盖在诱饵订单页上套取支付 PIN 码](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-c76ee205f5_b055e0dd.png)

#### 阶段 5：卸载正版银行应用并替换为内嵌致盲引擎的篡改版客户端

* **行为序列与强迫交互**：
  1. 面向重点锁定的 7 家印尼银行共 8 款客户端，Hirudo 通过无障碍识别已安装的银行应用并校验其签名证书；确认属正版后，向受害者弹出假“更新”提示。
  2. 由于篡改版银行包保留原包名与版本号但改用公开 Android 测试密钥重签名、无法覆盖安装，木马未经用户点击即自动唤起系统卸载器移除正版银行应用，并同步下载对应篡改版 APK，再借无障碍自动化驱动安装流程。
  3. 篡改版银行应用启动后，一旦检测到 RAT 写入的触发文件，即激活内置钩子引擎从应用进程内部致盲银行自有安全校验（包括签名检验、无障碍检测、防截屏保护及完整性证明），使攻击者可无阻碍实施实时控屏与盗刷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 检测到目标正版银行应用后，木马向受害者展示伪造“更新（update）”提示，掩护其自动卸载正版银行应用并替换为篡改版客户端。

---


![阶段 2 实景（机制参照）：Android 系统「安装未知应用（Allow from this source）」放行与后续无障碍授权引导页流程参照（图例为同行为序列恶意样本 Chrome 伪装释放器 545fb5d571ca 真机 UTG 实采）](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

### 真实样本静态逆向与代码对抗特征

* **最小化侵入与触发式内部钩子引擎**：逆向显示篡改版银行应用几乎完整保留原银行代码，仅在 `Application` 入口注入单行加载逻辑，用于载入结合开源 Java 挂钩框架（YAHFA）与原生层挂钩框架（Dobby）构建的内置引擎；该引擎仅在检测到 RAT 写入的共享触发标记文件时才激活，以规避独立静态或无上下文动态分析。
* **全方位内部校验致盲与完整性中继**：激活后的钩子引擎直接篡改银行进程内的多项自检结果——伪造返回正版签名证书以隐藏测试密钥、返回空无障碍服务列表以隐匿控屏组件、剥离 `FLAG_SECURE` 标记以放开远程录屏、使用公开泄露且部分已被 Google 列入吊销清单的 keybox 重签密钥证明，并将 Play Integrity 校验请求经明文 HTTP 中继至攻击者控制服务器以换取伪造放行结果。
* **工业化自动打包后台与安全薄弱点**：运营方维护免鉴权暴露的 APK 自动化重构面板，将外壳、RAT 载荷与银行补丁批量封装为可替换诱饵及篡改版银行包，并配合后台集中管理数千条受害者凭据、锁屏记录与财务画像；该对抗范式表明本地端侧完整性与防篡改信号在应用被替换后已不可单点采信，须在服务端结合会话绑定与证书吊销校验实施纵深风控。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hirudo: From Fake Updates to Patched Banking Apps - ThreatFabric](https://www.threatfabric.com/blogs/hirudo-from-fake-updates-to-patched-banking-apps)
* **权威网页报告 / 样本情报档案**：
* [MalwareBazaar 样本档案（b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99）](https://bazaar.abuse.ch/sample/b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99/)
* **真实下载样本**：
* 样本总库归档：[UnknownFamily_b2270c29b3d0_b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/UnknownFamily_b2270c29b3d0_b2270c29b3d0a49a716730d6ef108cffec0b1a4b159dd02e93333fb85e492b99.zip)
* 样本总库归档：[UnknownFamily_b2270c29b3d0a49a.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/UnknownFamily_b2270c29b3d0a49a.apk)
