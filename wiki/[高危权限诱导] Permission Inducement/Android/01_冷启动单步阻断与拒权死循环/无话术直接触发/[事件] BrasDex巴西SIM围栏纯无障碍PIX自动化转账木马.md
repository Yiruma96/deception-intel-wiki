# [事件] BrasDex巴西SIM围栏纯无障碍PIX自动化转账木马

* **攻击类型**：高危权限诱导（SIM 卡地理围栏 + Auto.js / 无障碍服务强迫授权 + 放弃登录覆盖层改用纯无障碍节点记录 + 基于 PIX 即时支付的 ATS 自动化转账）
* **活跃时间与地区**：2021 年底—2024 年（2022 年 12 月 ThreatFabric 首次披露时已活跃逾一年，2023 年 Zimperium 报告亦纳入追踪） · 巴西为主（硬编码校验巴西运营商 SIM 卡，Zimperium 遥测亦观测到澳大利亚、波兰受波及；与 Windows 桌面木马 Casbaneiro 共用投放链与后台，面板记录 Android 感染 1,013 例、Windows 感染 1,490 例，估计造成数十万巴西雷亚尔 / 数万美元经济损失）
* **涉事软件与样本**：
  * **恶意家族**：`BrasDex`（关联桌面端搭档木马：`Casbaneiro`，Delphi 编写，含比特币剪贴板劫持地址 `bc1q23dsv7wnngxj3prwjdegk9e2j6c4rs39qg86xk`）
  * **报告披露伪装应用与 SHA-256**：
    * 早期伪装 Android 系统设置应用；后期伪装为 `Santander Atualização`（`com.mydocs.documents`，SHA-256 `b549733ed3b77d97c7b2f9f651f22abc4df50899c01612a28ec6809d1a2c0040`）与 `GoogleDocs XML APK`（`com.mydocs.documents`，SHA-256 `7747a9912e2605b64430a27e3c5af3556c26b4cb04c7242ca4e2cad5b6b33363`、`26ea3906cd0c724b0e0adb5b6c00144e59aa89aac18cd608c6e5a22c28c8d644`）
  * **本地归档实样（SHA-256）**：`com.ourselves.resort`（伪装名 `Revised Bonus Authenticator`，无桌面图标；无障碍服务 `com.price.sixty.cure` 显示为 `Bonus Authenticator Helper`；设备管理接收器 `com.price.sixty.lieutenant`；通知监听 `chairman`）— SHA-256 `3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed`（本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BrasDex_3b66805144a1_3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.zip` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BrasDex_3b66805144a14cb0.apk`）
  * **C2 与目标应用**：C2 域名 `brasdex.com`；针对 10 款巴西银行与加密应用：`com.picpay`（PicPay）、`com.itau`（Banco Itaú）、`com.nu.production`（Nubank）、`com.bradesco`（Bradesco）、`br.com.gabba.Caixa`（CAIXA）、`com.santander.app`（Santander Brasil）、`br.com.original.bank`（Banco Original）、`br.com.intermedium`（Inter）、`br.com.bb.android`（Banco do Brasil）、`com.binance.dev`（Binance）
  * **高危权限与 API**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`MediaProjection`、`TYPE_ACCESSIBILITY_OVERLAY`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台同源投放与 SIM 卡地理围栏过滤

* **行为序列与强迫交互**：
  1. **跨平台同源投递**：BrasDex 与巴西老牌 Windows 银行木马 Casbaneiro 由同一批攻击者运营并共用分发投放点（桌面端以假冒巴西邮政投递失败邮件诱导下载 ZIP/MSI/AutoIt 多阶段 Delphi 载荷，移动端则伪装为银行更新包 `Santander Atualização`、文档工具 `GoogleDocs XML APK` 或系统设置/奖励认证组件诱导侧载）。
  2. **严格巴西 SIM 卡围栏**：木马安装启动后，会编程校验设备当前插入的 SIM 卡是否归属于巴西运营商；若检测到非巴西 SIM 卡，程序直接中止运行并永不回连 C2 服务器。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用名与服务标签（ThreatFabric 报告 & 本地实样 `3b668051`）】**
> * 伪装应用名：`"Santander Atualização"`（直译：桑坦德银行更新）、`"GoogleDocs XML APK"`、`"Revised Bonus Authenticator"`（直译：修订版奖金验证器）
> * 无障碍服务名与说明：`"Bonus Authenticator Helper"` / `"Certification required"`（直译：需要认证）

![阶段 1 实景（报告原图）：ThreatFabric 披露与 BrasDex C2 关联的跨平台感染面板统计——同一后端共管理 1,013 台受感染 Android 设备（BrasDex）与 1,490 台 Windows 设备（Casbaneiro）。](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-163bfc2126_9521c962.png)

#### 阶段 2：全屏无障碍遮罩与 `waitForEnabled(-1)` 死循环逼授权限

* **行为序列与强迫交互**：
  1. **冷启动遮罩与无限阻塞**：在本地归档实样 `com.ourselves.resort`（`3b668051`）中，应用隐藏桌面图标并在冷启动后铺设 `TYPE_ACCESSIBILITY_OVERLAY` 全屏遮罩（以认证/配置为名遮挡屏幕），随后直接跳转至系统无障碍设置页。
  2. **Auto.js 拒权死循环**：实样借助集成的 Auto.js 运行时原语 `waitForEnabled(-1)` 进行无限阻塞等待——只要用户拒绝开启仅标注 `"Certification required"` 的 `Bonus Authenticator Helper` 无障碍服务并返回，程序即持续重跳设置页直至获权。
  3. **拉取分银行 ATS 配置与钱骡账户**：校验通过且获权后，木马从 C2（`brasdex.com`）下发针对各家目标银行的 JSON 格式 ATS 自动化转账脚本以及收款钱骡标识（支持 `CEL` 手机号、`EMAIL` 邮箱、`CPF` 巴西个人税号三种 PIX 密钥格式）。
* **真实诱骗原话 / 界面文案**：原文与实样在设置页外未披露长段对话弹窗原文（服务说明仅含 `"Certification required"`）。

#### 阶段 3：放弃覆盖层改用纯无障碍节点监听与 `FLAG_SECURE` 探测

* **行为序列与强迫交互**：
  1. **告别传统登录覆盖层**：BrasDex 不像早期木马那样为各家银行单独维护假登录 HTML 覆盖层，而是直接监听目标银行 App 的前台启动与全部界面无障碍事件。
  2. **结构化窃取密码与余额**：用户在真银行 App 内输入密码及界面显示的账户余额会被实时提取，按 `<BANK_CODE> - <EVENT_TYPE> - <EVENT_VALUE>` 格式本地存储并回传 C2（如 `ITA - PW - 1234`、`BRA - START`；事件代码含 `START` 启动、`PW` 密码输入、`STUCK` 卡死超过 100 秒、`ABORT` 因权限或 API 过旧中止）。
  3. **动态规避防截屏标志**：本地实样静态分析发现其包含 `flag_secure_check` 探测逻辑，用于在受保护银行界面自动在录屏路线与无障碍节点读取路线间切换。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面诱骗文字（该阶段在真银行 App 内静默完成）。

![阶段 3 实景（报告原图）：ThreatFabric 绘制的 Android 银行木马演进路线图——指出 2021–2022 年以 BrasDex 为代表的新一代木马正从传统覆盖层（Overlays）转向更轻量灵活的无障碍日志记录与全自动转账系统（Full ATS）。](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-163bfc2126_3ecf2480.png)

#### 阶段 4：合法银行 App 内全自动 PIX 秒级转账与黑屏/模板遮蔽

* **行为序列与强迫交互**：
  1. **按 `stageId` 执行银行专属 ATS 状态机**：当条件（如 `getBlc`/`blc` 检测账户有可用余额、`acc-CPF` 校验收款类型、`textC-Pix. Item` 定位入口）满足时，木马在合法银行 App 内依次聚焦并点击 PIX 转账控件（支持同 `stageId` 多分支兼容不同认证路径）。
  2. **自动回填金额、钱骡密钥与窃取密码**：脚本调用银行专属填值指令（如 Bradesco 的 `BRASetVal`、Nubank 的 `NUSetVal`、Itaú 的 `ITASetVal`、Santander 的 `SANSetVal`、CAIXA 的 `CXSetVal`、Inter 的 `INTSetVal`、Banco Original 的 `ORISetVal`）以及 `setPw`/`SetPwCharAt` 自动填入先前记录的交易密码。
  3. **遮蔽屏幕与免 MFA 完成划转**：执行自动化操作期间，脚本可调用 `template` / `logTemplate` 在屏幕叠加纯色遮罩掩盖转账过程；由于巴西 PIX 即时支付在已登录的移动端银行 App 内授权即可生效且无需额外 MFA，资金直接从受害者本人真机与常用会话转入钱骡账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 `template` 遮罩层具体显示文本。

---

### 真实样本静态逆向与代码对抗特征

* **C2 日志格式与 ATS JSON 剧本结构（ThreatFabric 逆向还原）**：
  * 击键与状态上报格式：
    ```text
    FORMAT: <BANK_CODE> - <EVENT_TYPE> - <EVENT_VALUE>
    EXAMPLE: ITA - PW - 1234
    EXAMPLE: BRA - START
    ```
  * 分银行 ATS 自动化转账动作片段（以 PIX CPF 节点导航与 Bradesco 填值为例）：
    ```json
    {
        "stageId": 2,
        "conditions": ["textC-Pix. Item"],
        "run": ["clickCurrentNode"]
    }, {
        "stageId": 3,
        "conditions": ["textCL-cpf", "acc-CPF"],
        "run": ["clickCurrentNode"]
    }, {
        "stageId": 4,
        "conditions": ["textC-+100", "className-Button"],
        "run": ["next", "BRASetVal"]
    }
    ```
  * **ATS 核心条件与动作原语**：包含 `textC` / `textCL` / `descC` / `resName` / `isClickable` / `getBlc` / `noBlc` / `acc` / `isStuck`（100 秒卡死检测）等 36 项条件判断，以及 `clickCurrentNode`、`clickNode`、`setText`、`setPw`、`SetPwCharAt`、`template`、`logTemplate`、`sleepTolerance`、`finish` 及各银行专属 `*SetVal` 等 34 项动作。
* **本地实样 `com.ourselves.resort`（`3b668051`）字节级实证**：
  * 未加壳双 DEX（共 9,064,140 字节，`minSdk=21`、`targetSdk=28`），AndroidManifest 声明 25 项权限，采用随机英文词典生成的自签名证书（`CN=exclusively, OU=exit, O=war, L=inner, ST=outline, C=cube`）。
  * 包内嵌入 34 份 Auto.js Rhino 运行时 JS 脚本（包括带中文注释 `//重定向importClass使得其支持字符串参数` 的 `assets/init.js` 以及 `assets/modules/__RootAutomator__.js`、`__automator__.js`），与同属拉美 PIX 盗刷生态的 `PixPirate` 呈现同源自动化构建工厂特征（仅随机替换包名与组件名）。
  * DEX 明文命中 13 项高危能力接口：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`dynamic_dex_loader`、`flag_secure_check`、`keyguard_pin_check`、`mediaprojection_capture`、`package_installer_session`、`type_accessibility_overlay`、`virtual_display`、`webview_js_interface`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: BrasDex — A New Brazilian ATS Android Banker with Ties to Desktop Malware](https://www.threatfabric.com/blogs/double-trouble-in-latam)
  * [Zimperium: 2023 Mobile Banking Heists Report (PDF)](https://lp.zimperium.com/hubfs/MAPS_MTD/WP/FIN/2023_Mobile_Banking_Heists_Report.pdf)
* **真实下载样本**：
  * `3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed`（`com.ourselves.resort` / `Revised Bonus Authenticator`）— [MalwareBazaar 档案](https://bazaar.abuse.ch/sample/3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed/) ｜ 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BrasDex_3b66805144a1_3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BrasDex_3b66805144a14cb0.apk`
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] BrasDex巴西假银行升级界面Santander Atualizacao诱开无障碍自动转PIX.md`）：`519d76eb6fea8b1a699c3a543b5f5eafab883ed92f6d207b8fa0189482b72ba1`、`5a3b2128c550829ab357abd7c830506df73893e204a8e2578fc1e61a72de3df5`
