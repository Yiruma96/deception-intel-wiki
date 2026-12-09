# [事件] Dark Herring百余万级工具应用高仿本地验证页代计费诈骗集群

* **攻击类型**：金融欺诈 · 移动恶意订阅 / 运营商直接代计费（Direct Carrier Billing, DCB）诱导订阅诈骗（伪装合法工具类 Android 应用集群 + WebView 动态加载高仿本地化验证页）
* **活跃时间与地区**：2020 年 3 月至 2021 年 11 月（最早上传至 Google Play 可追溯至 2020 年 3 月，持续提交至 2021 年 11 月，2021 年底至 2022 年初由 Zimperium 披露并协调下架） · 覆盖全球 70 余个国家和地区（受电信运营商消费者保护机制强弱影响，部分国家受损尤为严重） · 涉事应用约 470 款、累计尝试感染并被下载安装至超过 1.05 亿台（105M+）Android 设备、月均代扣订阅费约 15 美元、每月形成数百万美元级持续非法现金流，总涉案金额估计达数亿美元级别（hundreds of millions of dollars）
* **涉事软件与样本**：
  * **恶意家族**：Dark Herring（Zimperium zLabs 命名，与此前约 1000 万感染量的 GriftHorse 家族手法相似但代码库与基础设施独立、归属不同威胁团伙）
  * **伪装应用集群**：约 470 款分布于多个不同应用分类的正常可用 Android 工具/实用应用（经 Google Play 及第三方应用商店分发；报告抓包实样可见 Wi-Fi 信号增强类应用包名 `com.prosignalstrength.wifiboosterpro`）
  * **高危权限与载体特征**：商店描述与所申请系统权限表面完全正常，应用自身具备宣称的基础实用功能，依赖内置 Android WebView 加载云端载荷
  * **涉诈基础设施与支付通道**：第一阶段 CloudFront 代理域名（实样截图见 `dex4fgqausej1.cloudfront.net`）、AWS S3 静态资源托管（HTML 标题 `Appsdk` 及 JS/CSS 资源）、AWS API Gateway 节点（`*.execute-api.eu-central-1.amazonaws.com/live/keylookup` 与 `/API/InAppWAP/`）；支付通道为电信运营商直接代计费（Direct Carrier Billing, DCB）高级付费订阅服务；完整 IOC 列表由 Zimperium 公布于 `https://github.com/Zimperium/DarkHerring`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合规表象潜伏与多分类应用商店分发

* **行为序列与强迫交互**：
  1. 威胁团伙自 2020 年 3 月至 2021 年 11 月持续开发并向 Google Play Store 与第三方 Android 应用商店批量提交约 470 款独立构建（非简单换皮克隆）的恶意应用，广泛分布于多个不同应用分类以最大化触达面。
  2. 这些应用在商店简介与所请求的 Android 系统权限上均表现得完全无害，且绕过了常规杀毒引擎检测；同时每款应用均提供与其宣传相符的真实可用功能，导致受害者在安装使用后长期将其保留在手机或平板设备中，累计安装量突破 1.05 亿次。
* **真实诱骗原话 / 界面文案**：原文未披露应用商店详情页具体逐字诱骗文案；据报告描述，涉事应用在商店说明与权限清单层面刻意维持无害外观（`"appear harmless when looking at the store description and requested permissions"`），并在端侧实际兑现宣称的基础工具功能以制造虚假安全感。

#### 阶段 2：端侧静默指纹回传、IP 地理筛选与云端 JS 载荷下发

* **行为序列与强迫交互**：
  1. 受害者安装并启动涉事应用后，应用从硬编码字符串、资源字符串或解密字符串中提取第一阶段 URL（均托管于 Amazon CloudFront 代理节点），并在内置 Android WebView 中发起 `HTTP/2 GET` 请求，请求参数中携带应用包名与设备唯一标识片段（如 `GET /?com.prosignalstrength.wifiboosterpro_abd5a4cd8d561cae`）。
  2. 第一阶段 CloudFront 响应返回 HTML 页面（`<title>Appsdk</title>`），页面内嵌入托管于 AWS S3 实例的多组 JavaScript 与 CSS 样式资源链接。
  3. 端侧 WebView 加载并执行上述 JS 脚本后，依据内置逻辑向 `*.execute-api.eu-central-1.amazonaws.com/live/keylookup` 接口发起 `POST` 请求，回传应用生成的设备唯一标识符、系统语言、国家/地区配置及暴露在通信中的受害者公网 IP 地址。
  4. 服务端依据受害者 IP 地理位置与返回的受支持国家列表（supported countries）实施筛选决策：仅针对所在国家支持且缺乏严格 DCB 保护的用户下发后续订阅配置与定制化最终阶段网页 URL。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的交互文案（第一阶段通信在 WebView 加载过程中后台静默完成，未向用户展示显式提示）。

![阶段 2 实景（报告原图）：Android WebView 向 CloudFront 第一阶段域名发起携带应用包名的 GET 请求](../../../assets/report_screenshots/p3_ff/zimperium-com-4021c8b278_1ed2de0f.png)

![阶段 2 实景（报告原图）：CloudFront 返回含 Appsdk 标题及 AWS S3 托管 JS/CSS 资源的 HTML 响应](../../../assets/report_screenshots/p3_ff/zimperium-com-4021c8b278_c5536a3f.png)

![阶段 2 实景（报告原图）：下发的 JavaScript 载荷暴露 live/keylookup 端点、InAppWAP 基址与 Adjust 归因配置](../../../assets/report_screenshots/p3_ff/zimperium-com-4021c8b278_de765910.png)

#### 阶段 3：高仿本地语言验证网页跳转与手机号诱骗提交

* **行为序列与强迫交互**：
  1. 确认受害者位于目标国家/地区后，WebView 将其重定向至由服务端动态定制的最终阶段网页；该页面依据受害者 IP 所在国家自动匹配当地语言文本、国旗标识与对应国家区号，以增强本地用户的信任感。
  2. 网页向受害者展示“身份验证 / 核验”流程，要求用户输入自己的手机号码；受害者基于对合法工具应用及本地语言界面的信任，在表单中填写并提交手机号。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Zimperium 与 SecurityWeek 披露，受害者被跳转至按 IP 地理定位动态定制语言文本、国旗与区号的本地化验证网页，界面以「身份核验 / 安全验证（for verification purposes / allegedly for verification purposes）」为由要求用户输入其手机号码。

#### 阶段 4：静默开通运营商代计费（DCB）订阅与长期按月扣款

* **行为序列与强迫交互**：
  1. 受害者提交手机号后，实际并非完成应用身份验证，而是将手机号直接提交至后端绑定的高级付费服务（Premium Service）运营商直接代计费（Direct Carrier Billing, DCB）订阅接口。
  2. 运营商代计费系统随即静默为该手机号开通按月自动扣费的高级订阅服务，直接将费用计入受害者的每月移动话费账单中，月均扣费约 15 美元。
  3. 由于不会触发银行卡消费提醒，且原工具应用仍可正常使用，受害者往往在数月之后才察觉话费账单异常；即便发现异常，受害者也几乎没有有效的资金追索渠道，使攻击团伙得以持续数月乃至数年稳定收割数亿美元级非法收益。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立弹窗或扣费确认页面逐字话术（订阅过程直接利用受害者已提交的手机号在后台对接运营商代计费完成扣款）。

---

### 真实样本静态逆向与代码对抗特征

* **WebView 第一阶段隐蔽通信与伪装头特征**：
  * 抓包显示应用通过 Android WebView（User-Agent 含 `wv` 标识）请求 CloudFront 代理节点，同时携带 `X-Requested-With: com.prosignalstrength.wifiboosterpro` 与查询串 `/?<package_name>_<device_or_session_hash>`，将第一阶段入口隐藏在硬编码、资源文件或加密字符串中以规避静态特征扫描。
* **AWS 多阶段 JS 载荷与配置解析逻辑（摘自 Zimperium 报告图 3 原始 JS 响应）**：
  * 响应脚本（`Content-Length: 82167`、`filesVersion="2.14"`）在初始化阶段定义控制变量与归因追踪结构，通过 `live/keylookup` 拼接动态后端端点 `/API/InAppWAP/` 并集成 Adjust 与 Facebook 上报开关：
  ```javascript
  var GeneralSettings,Disclaimers,BChannels,theme,textBox,closingURLs,flowExtraParam,button,IDPaymen
  SubscriptonType=1,userServiceInKey=!0,adjustid="",osVersion="",os="Android",CGRedirection="",isUnl
  html",appVersionCode="",filesVersion="2.14",reportToFb=!0,typeOfBuild=1,checkboxRequired="",enterC
  pl.execute-api.eu-central-1.amazonaws.com/live/keylookup",dynamobody="",dynamoresponse="",ispre=!1
  baseurl="https://"+endpoint+"/API/InAppWAP/",campid=-1,serviceid=-1;
  var Adjustappconfig=[{
    packagename:"",token:"",scheme:"",flow:"",flowname:""
  }];
  ```
* **大规模工程化对抗与反查特征**：
  * 涉事 470 款应用并非简单重复打包克隆，而是覆盖多类日常功能且各自独立实现正常业务逻辑，仅在底层共享该套 WebView + CloudFront 代理 + AWS API 架构，大幅提高应用商店审核与传统终端安全软件的关联检出难度；截至报告发布时 Google Play 已下架全部涉事应用并由托管商关停钓鱼站点，但第三方应用库中仍残留侧载安装包。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Financially Motivated Mobile Scamware Exceeds 100M Installations - Zimperium](https://zimperium.com/blog/dark-herring-android-scamware-exceeds-100m-installations)
  * [Over 100 Million Android Users Installed 'Dark Herring' Scamware - SecurityWeek](https://www.securityweek.com/over-100-million-android-users-installed-dark-herring-scamware)
