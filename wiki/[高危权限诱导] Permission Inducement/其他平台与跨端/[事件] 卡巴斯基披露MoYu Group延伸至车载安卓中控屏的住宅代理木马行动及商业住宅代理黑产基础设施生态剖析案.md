# [事件] 卡巴斯基披露MoYu Group延伸至车载安卓中控屏的住宅代理木马行动及商业住宅代理黑产基础设施生态剖析案

* **攻击类型**：固件更新渠道滥用；多阶段后门与住宅代理僵尸网络
* **活跃时间与地区**：2025 年 5 月 27 日（趋势科技发布住宅代理生态研究，含覆盖 80 个国家 1,500 个目标端点的流量监测分析）；2026 年 6 月（卡巴斯基发现车载中控屏攻击活动）至 2026 年 8 月 21 日（公开披露） · 全球范围（商业住宅代理生态涉及数百万级消费终端 IP 池）
* **涉事软件与样本**：受影响平台为基于 DoFun 的多款 Android 车载信息娱乐中控屏（Car Head Units，含原厂预装与后装设备）；滥用合法系统更新组件 `TWCore`；释放器 `JarService`；关联攻击组织与僵尸网络为 `MoYu Group` 与 `BadBox`（生态报告亦提及 `Lemon Group` 的预感染 AOSP 设备模式）；管理面板与商业住宅代理网站 `PXYEDGE`、`ProxyForU` 共享网页嵌入 URL 资产；原文未披露具体包名、签名证书或样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：车机更新通道滥用与消费端代理节点扩编

* **行为序列与强迫交互**：
  1. 攻击者将目标延伸至配备 SIM 卡槽并长期联网的 Android 车载信息娱乐中控屏，利用 DoFun 车机固件内置的软件更新机制作为初始投递入口。
  2. 合法系统应用 `TWCore` 原本负责遥测采集并从厂商服务器拉取应用安装/更新指令；攻击者滥用该分发信道直接向车机下发恶意载荷（DoFun 接获卡巴斯基通报后表示已修复该问题）。
  3. 结合趋势科技对住宅代理黑产的生态调研，同类住宅代理运营方还通过廉价 IoT / AOSP 设备的软硬件供应链预装，或以免费/低价软件换取用户宽带共享的方式持续扩充终端出口节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：多阶段释放在端侧无界面隐蔽驻留

* **行为序列与强迫交互**：
  1. 攻击者通过名为 `JarService` 的释放器执行多阶段安装流程，以规避端侧安全检测。
  2. 恶意载荷以普通用户应用形态落盘，但不包含任何可见用户界面（UI），在车主无感知的状态下于后台持续静默运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：设备特征采集与模块化远控扩展

* **行为序列与强迫交互**：
  1. 驻留载荷采集车机基础环境信息（包括屏幕分辨率、设备型号、已连接 Wi-Fi 标识及 MAC 地址）并回传控制端。
  2. 攻击者内置多类远控指令能力，用于弹出非预期广告、实施广告欺诈以及按需下载加载额外恶意模块；趋势科技亦指出部分住宅代理网络正从纯流量转发转向端侧模块化任务执行，以进一步对抗网络层检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：关联商业住宅代理生态并赋能反欺诈绕过

* **行为序列与强迫交互**：
  1. 关联溯源显示，该车机僵尸网络管理面板的网页代码中包含与商业住宅代理服务网站 `PXYEDGE` 和 `ProxyForU` 共享的嵌入 URL 资产，指向与 `BadBox` 密切相关的 `MoYu Group`。
  2. 在商业住宅代理生态中，受感染消费端设备（手机、电视盒、路由器及联网车机）的真实 IP 与用户正常流量高度混杂，使传统 IP 黑名单失效，进而被下游黑产用于绕过金融机构与电商反欺诈风控、凭据填充、数据抓取及广告欺诈；防御侧需转向结合会话特征与连接层指纹（如 JA4+ 网络指纹）的风险识别机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：趋势科技报告展示的多家商业住宅代理服务商面向 AI 数据抓取推广千万至亿级住宅 IP 池页面](../../assets/report_screenshots/p1_perm/www-trendmicro-com-2874334932_5ac3f863.png)

![阶段 4 实景（报告原图）：趋势科技报告对比防弹主机（Bulletproof Hosting）与住宅代理（Residential Proxies）在规避封禁与反欺诈绕过能力上的核心差异](../../assets/report_screenshots/p1_perm/www-trendmicro-com-2874334932_6b3fff61.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Discovers Malware Campaign Targeting Android Car Head Units Linked to MoYu Group, BadBox & PXYEDGE/ProxyForU - Kaspersky](https://www.kaspersky.com/about/press-releases/kaspersky-discovers-a-malware-campaign-targeting-car-head-units)
  * [The Rise of Residential Proxies as a Cybercrime Enabler Bypassing Enterprise Anti-Fraud Systems - Trend Micro](https://www.trendmicro.com/vinfo/gb/security/news/cybercrime-and-digital-threats/the-rise-of-residential-proxies-and-its-impact-on-cyber-risk-exposure-management)
