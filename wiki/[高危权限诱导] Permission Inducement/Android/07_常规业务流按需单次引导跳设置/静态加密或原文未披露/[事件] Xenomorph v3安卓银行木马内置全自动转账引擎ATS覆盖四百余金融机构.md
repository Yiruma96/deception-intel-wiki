# [事件] Xenomorph v3安卓银行木马内置全自动转账引擎ATS覆盖四百余金融机构

* **攻击类型**：高危权限诱导（无障碍服务滥用） · 移动银行木马与自动化转账（ATS）
* **活跃时间与地区**：2022 年 2 月首次发现；2023 年 3 月披露 v3 版本及 400+ 机构测试目标库；2023 年 8 月中旬至 9 月开展欧美新一轮活跃投递（标签 `RUN-AUG1508-HIDE-1`），2023 年 9 月 25 日公开披露 · 覆盖西班牙（数周内超 3,000 次下载）、美国（超 100 次下载，新增 30 余家美国主流银行目标）、葡萄牙（超 100 次下载）及意大利、比利时、加拿大等全球多地；全量测试配置涵盖逾 400 家银行及主流加密钱包，2023 年秋季活跃样本单包覆盖超 100 个金融与加密目标
* **涉事软件与样本**：恶意家族 `Xenomorph v3`（`Xenomorph.C`，由 `Hadoken Security Group` 研发运营）；分发载体包括 Zombinder 捆绑体 `CoinCalc`（`com.samruston.flip`，`15e3c87290957590dbaf4522645e92933b8f0187007468045a5bd102c47ea0f4`）投递的伪装 `Play Protect` 载荷（`com.great.calm`，`9ce2ad40f3998860ca1ab21d97ea7346bf9d26ff867fc69c4d005c477c67a899`），以及 2023 年 8–9 月通过钓鱼页投递的伪装 `Chrome` 更新样本（`com.peace.frequent`，`e2646afca109162f66b117ca8a7feed0272ab6d8822132dafd2d54d7553cbfde`；`com.mtnyrvojt.qtbxtwjnq`，`259e88f593a3df5cf14924eec084d904877953c4a78ed4a2bc9660a2eaabb20b`；`com.uhtvqsutg.igogiciut`，`257f041d1b6ed82808cd8ef07ec84cf141c38e5374b654de46879a3bc180c79c`）；关联基础设施含 `vldeolan[.]com`、`fobocontentplus[.]online`、`airlinesimulator[.]io`、`92l[.]info` 等；同源分发服务器还曾并行投递 `ExobotCompact/Octo` 及 Windows 窃密木马 `RisePro`、`LummaC2`；滥用权限涵盖无障碍服务、通知访问、默认短信角色及系统/存储写入权限。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多渠道伪装更新引流与跨平台同源分发

* **行为序列与强迫交互**：
  1. 2023 年初战役中，攻击者借助 `Zombinder` 将恶意载荷与合法货币换算器 `CoinCalc` 捆绑，诱骗受害者下载伪装为 Google `Play Protect` 的“更新包”。
  2. 2023 年 8–9 月新一轮活跃战役（标签 `RUN-AUG1508-HIDE-1`）转为通过钓鱼网页伪装成 `Google Chrome` 浏览器更新诱导侧载 APK，数周内仅西班牙一地即产生逾 3,000 次下载，美国与葡萄牙各超 100 次；同一投递服务器后续还轮换分发 `Octo` 以及面向桌面端的 `BrowserUpdate.zip`（关联 `RisePro` 与 `LummaC2` 窃密木马）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（伪装 Play Protect / Chrome 更新诱饵）】**
> * 钓鱼网页与 Zombinder 捆绑体以通用系统或浏览器组件升级为幌子，分别伪造 Google `Play Protect` 更新提示与 `Chrome` 浏览器更新页面，诱使受害者下载并侧载安装恶意 APK（报告未披露网页或弹窗逐字原话）。

![阶段 1 实景（报告原图）：ThreatFabric 披露的 Hadoken Security Group 地下通告截图](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-e9dba0b38f_b52e099a.png)

#### 阶段 2：诱导开启无障碍权限与多厂商系统防撤权加固

* **行为序列与强迫交互**：
  1. 恶意应用启动后诱导受害者授予无障碍服务权限，随后立即触发内置的机型适配自动化模块（重点覆盖合计约占安卓市场半壁江山的 Samsung One UI 与 Xiaomi MIUI）。
  2. 在无需受害者继续交互的情况下，木马自动放行自身所需权限、获取通知访问与默认短信应用角色、关闭 Play Protect 与小米省电休眠（Doze 模式），并部署防卸载、防撤回无障碍权限、防恢复出厂设置及设置页点击拦截等持久化防护；2023 年秋季版进一步新增自动授予存储写权限模块与防熄屏保活机制（`antisleep`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：动态加密覆盖层钓鱼与多因子会话窃取

* **行为序列与强迫交互**：
  1. 木马从远端覆盖层服务器拉取经定制算法与 AES 加密的钓鱼模板，在受害者打开目标金融或加密钱包应用时动态解密并置顶显示高仿登录页，窃取账号、密码及银行卡等敏感信息；目标覆盖摩根大通（Chase）、美国银行（Bank of America）、花旗（Citi）、富国（Wells Fargo）、Zelle 及 MetaMask、Coinbase、Binance 等百余至四百余家机构。
  2. 除覆盖层外，木马还通过内置 WebView 诱导登录窃取有效会话 Cookie，并调用专用自动化模块抓取同机 Google Authenticator 生成的 6 位 MFA 验证码及截获银行短信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧全自动 ATS 转账与反检测隐匿收割

* **行为序列与强迫交互**：
  1. 借助内置的 RUM 自动化转账（ATS）引擎，木马依据条件与循环逻辑直接在受害设备上无人值守地完成账户余额探测、转账发起、MFA 验证码自动提取回填与最终确认。
  2. 2023 年秋季变体补充了精确坐标模拟点击能力（`clickOnPoint`）以灵活补足零散界面操作，并通过 `antisleep` 保持屏幕常亮以防自动化转账中断；同时引入 `Mimic` 界面伪装能力，在启动时拉起正常网页或指定界面，避免因“隐藏桌面图标”这一典型恶意特征触发终端安全告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体话术。

![阶段 4 实景（报告原图）：ThreatFabric 披露的 Hadoken 组织 Xenomorph 第三代（Xenomorph.C）RUM 无障碍运行时引擎宣传截图](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-e9dba0b38f_ef564dca.png)

---

### 真实样本静态逆向与代码对抗特征

* **决策树级 ATS 模块化引擎**：内置于加密配置中的 RUM/ATS 模块以结构化 JSON 描述条件判断、循环控制与终止边界，可跨应用检索 UI 节点并模拟完整人工操作流；针对碎片化安卓生态内置大量按 OEM 系统与 API 版本精细划分的防卸载、防重置与权限自授模块。
* **反检测行为演进（Mimic 与 Antisleep）**：传统银行木马常靠隐藏启动器图标躲避排查，但易被风控引擎标记高风险；Xenomorph 新增 `Mimic` 机制（配合 `IDLEActivity` 展示合法网页）以模拟正常应用生命周期，同时复用通知推送逻辑控制 `antisleep` 状态位维持设备唤醒，并增加基于屏幕坐标的轻量化无障碍点击指令提升远控灵活性。
* **加密覆盖层与 MaaS 协同生态**：覆盖层模板经自定义算法与 AES 复合加密下发；分发基础设施同时承载多款移动与桌面 MaaS 家族，反映出跨平台凭据收割与分销外包高度职业化的运作模式。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Xenomorph v3 ATS Targeting 400+ Institutions](https://www.threatfabric.com/blogs/xenomorph-v3-a-new-variant-with-ats-targeting-more-than-400-institutions)
  * [ThreatFabric: Xenomorph US Campaign](https://www.threatfabric.com/blogs/xenomorph)
