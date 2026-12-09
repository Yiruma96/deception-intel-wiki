# [APT] Salt Typhoon深度渗透电信运营商骨干路由器与关键基础设施行动

* **攻击类型**：国家级 APT 关键基础设施渗透（利用网络边界与骨干路由器已知漏洞 · 固件与配置篡改持久化 · 跨网长期隐蔽间谍监听）
* **活跃时间与地区**：多国真实入侵调查持续至 2025 年 7 月；2025 年 8 月 27 日由美国 CISA、NSA、FBI 及国际合作伙伴联合发布预警 · 覆盖全球多国多洲，重点波及电信（telecommunications）、政府（government）、交通（transportation）、住宿（lodging）与国防（defense）核心网络
* **涉事软件与样本**：
  * 威胁行为体：中华人民共和国国家级支持的高级持续性威胁（APT）行为体；其活动与安全业界所追踪的 `Salt Typhoon`、`OPERATOR PANDA`、`RedMike`、`UNC5807` 及 `GhostEmperor` 等命名簇存在重叠（本联合预警聚焦行为本身而未采用单一商业别名）
  * 目标核心设备：电信运营商大型骨干路由器（large backbone routers），尤其是运营商边缘路由器（provider edge, PE）与客户边缘路由器（customer edge, CE）
  * 持久化与对抗手段：篡改路由器固件（firmware）与运行配置（configurations）以规避安全检测；详细技战术指标与 IoC 指向完整联合公告 [AA25-239A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-239a?utm_source=SaltTyphoon&utm_medium=AlertAdvisory)

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标网络边界与低可见性骨干设备侦察

* **行为序列与强迫交互**：
  1. 威胁行为体将攻击重心锁定在全球关键基础设施网络，首要目标为电信运营商大型骨干路由器，尤其是通常缺乏日志可见性（lack visibility）且难以实施常态化安全监控的运营商边缘（PE）与客户边缘（CE）路由器。
  2. 同步覆盖电信、政府、交通、住宿及国防等高敏感行业网络，为跨组织、跨区域的长期情报收集铺设接入面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用网络设备已知漏洞突破初始访问

* **行为序列与强迫交互**：
  1. 攻击者针对面向公网且存在已知安全漏洞的电信运营商骨干路由器及 PE/CE 边缘路由器发起漏洞利用（exploiting vulnerabilities）。
  2. 由于网络专用路由器设备往往缺少传统主机侧 EDR 监控与细粒度遥测能力，初始入侵与权限获取过程难以及时触发常规告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：固件与配置篡改实现长期免检驻留

* **行为序列与强迫交互**：
  1. 成功控制边缘与骨干路由设备后，攻击者直接修改路由器固件及系统配置文件（modify router firmware and configurations），以隐藏恶意活动并规避配置审计与异常流量检测。
  2. 借由对路由基础设施的底层改造，攻击者在目标网络内部构建起极其稳固的长期持久化立足点（long-term footholds）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨洲际长期潜伏与全球情报体系回传

* **行为序列与强迫交互**：
  1. 截至 2025 年 7 月的多国联合事件调查证实，攻击者已在多国电信、政府、交通、住宿及国防网络中维持持久化、长期性的隐蔽访问权限。
  2. 攻击者通过持续潜伏于全球多地关键通信骨干节点，源源不断地窃取高价值网络与目标数据，为背后的全球间谍体系提供情报支撑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CISA Joint Advisory: Countering State-Sponsored Actors (Salt Typhoon)](https://www.cisa.gov/news-events/alerts/2025/08/27/cisa-and-partners-release-joint-advisory-countering-chinese-state-sponsored-actors-compromise)
