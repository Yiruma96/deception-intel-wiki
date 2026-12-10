# [事件] Zimperium首发披露PixRevolution代理控屏木马（2026-03）：实时劫持巴西PIX即时支付与无障碍注入链

* **攻击类型**：高危权限诱导 · 代理控屏型 Android 银行木马（实时屏幕流监控 + 无障碍界面注入 + 即时支付交易劫持）
* **活跃时间与地区**：2026 年 3 月由 Zimperium zLabs 披露 · 巴西（直击 PIX 即时支付体系；原文背景指出巴西逾 76% 人口、超 1.5 亿注册用户使用 PIX，月交易量超 30 亿笔，zLabs 共分析 14 个恶意样本）
* **涉事软件与样本**：恶意家族 `PixRevolution`（含独立 RAT 及两阶段 Dropper 样本）；伪装品牌包括 `Expedia: viagem, hotel, voo`（Expedia）、`Sicredi X`（Sicredi）、`Correios`（巴西邮政）、`Reconhecimento XP`（XP Investimentos）、`STJ`（巴西高等法院）、`Central Caçamba`、`PARANA CAÇAMBAS`、`Avg Antivirus`、`PILATESEMCASA`；内置 10 家巴西主流金融机构徽标资源（涵盖 Nubank、Itaú Unibanco、Banco do Brasil、Caixa Econômica Federal、Santander Brasil、PicPay、PagSeguro、Sicredi、XP Investimentos 等）；涉及高危权限为 Android 无障碍服务（服务名 `Revolution`）与屏幕捕获权限（`MediaProjection`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒应用商店引流与恶意 APK 侧载

* **行为序列与强迫交互**：
  1. 攻击者在自控域名搭建高仿 Google Play 商店落地页，完整复刻应用评分、下载量、简介与「安装」按钮，借 Expedia、巴西邮政（Correios）及高等法院（STJ）等高频或权威品牌获取信任。
  2. 用户点击安装按钮后，实际绕过官方商店直接下载恶意 APK；部分样本为释放器（Dropper），安装后利用系统包安装机制静默释放内嵌的远控木马主体并隐藏自身图标。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Google Play 落地页展示文案】**
> * `"Expedia: viagem, hotel, voo"`（Expedia：旅行、酒店、航班）
> * `"4,9★ | 50 mi+ Downloads | Instalar"`（4.9 星 | 5000 万+ 下载 | 安装）

![阶段 1 实景（报告原图）：仿冒 Google Play 商店页面，以 Expedia 应用名义诱导用户点击“Instalar”侧载恶意 APK](../../../../assets/report_screenshots/p1_perm/zimperium-com-6f19426a21_f0baac4b.png)

#### 阶段 2：端内社工引导骗取无障碍权限

* **行为序列与强迫交互**：
  1. 恶意应用启动后展示前端网页构建的新手引导界面，要求用户开启名为 `Revolution` 的无障碍服务，并针对 Samsung、Xiaomi、Motorola 等主流机型提供分步操作指引。
  2. 一旦受害者按引导完成授权，页面随即跳转至正版巴西银行（Banco do Brasil）官网以掩盖异常，木马则在后台获得跨应用界面读取与手势交互能力。
* **真实诱骗原话 / 界面文案**：

> **【权限引导页承诺文案】**
> * `"Revolution"`（所申请的无障碍服务伪装名称）
> * `"This permission is only used to enable app features. No personal information is collected."`（“此权限仅用于启用应用功能，不会收集任何个人信息。”）

#### 阶段 3：后台持续投屏与金融交易关键词监测

* **行为序列与强迫交互**：
  1. 木马借前台服务维持常驻并与远端控制端建立持久化通信，同时通过屏幕镜像能力将受害者端侧画面实时回传给远端人工操作员或 AI 代理。
  2. 无障碍模块持续监测全设备应用界面文本，对照内置的 80 余条葡萄牙语金融与 PIX 交易关键词（涵盖 PIX 支付、银行转账、账户余额、账单缴费与投资确认等）；命中后即向远端推送上下文告警及画面快照，等待受害者进入真实银行转账流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前端诱骗话术。

#### 阶段 4：即时支付确认前遮罩与收款账户实时劫持

* **行为序列与强迫交互**：
  1. 受害者在正版银行 App 内正常通过身份核验、输入转账金额与预期收款人 PIX 密钥后，实时盯屏的远端代理即时触发劫持指令。
  2. 木马立即弹出全屏本地加载遮罩阻挡视线，并按目标银行匹配对应机构徽标增强迷惑性；在遮罩背后，木马定位当前可编辑输入框将收款人密钥替换为攻击者账号，并基于界面控件树动态定位确认按钮模拟点击提交。
  3. 数秒后遮罩消失，受害者看到正常的「转账完成」页面而误以为交易无误；由于 PIX 清算实时且不可逆，资金即时流向攻击者且极难追回。
* **真实诱骗原话 / 界面文案**：

> **【交易劫持期间全屏加载遮罩文案】**
> * `"Aguarde…"`（“请稍候……”）

---

### 真实样本静态逆向与代码对抗特征

* **两阶段静默投递架构**：部分样本将远控主体封装在应用资源目录内，借助 Android 系统安装会话机制完成静默部署并隐藏释放器图标，降低用户感知。
* **广谱无障碍与投屏能力组合**：样本在无障碍配置中请求全局事件监听、窗口内容读取及手势派发能力，并与基于 `MediaProjection` 的实时画面采集结合，形成典型的初始访问、端侧采集与实时交互劫持能力闭环。
* **与银行界面解耦的代理在环（Agent-in-the-Loop）模式**：样本不硬编码目标银行列表，也不依赖易受 UI 改版影响的固定坐标或传统凭证钓鱼覆盖页；其通过编码混淆的金融关键词触发远端代理介入，并依托动态 UI 树查询与银行主题化遮罩实现跨行泛化适配。
* **对抗检测启示**：由于样本不利用已知系统漏洞且主要滥用用户主动授予的合法系统权限，传统静态特征与固定包名黑名单难以覆盖，防御侧需聚焦「侧载无障碍服务 + 活跃投屏流 + 金融应用前台输入篡改」的复合行为监测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PixRevolution: The Agent-Operated Android Trojan Hijacking Brazil's PIX Payments in Real Time - Zimperium](https://zimperium.com/blog/pixrevolution-the-agent-operated-android-trojan-hijacking-brazils-pix-payments-in-real-time)
* [PixRevolution android trojan hijacks Brazil's PIX payments through real-time screen surveillance - Intelligent CIO](https://www.intelligentcio.com/latam/2026/03/11/pixrevolution-android-trojan-hijacks-brazils-pix-payments-through-real-time-screen-surveillance)
