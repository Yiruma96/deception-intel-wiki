# [sample] macOS Inqtana (Niqtana) 蓝牙 OBEX/RFCOMM 近场传播蠕虫样本（83e4e135）

* **攻击类型**：近场蓝牙协议社工投递 · 跨设备蠕虫扩散与后台自启驻留
* **活跃时间与地区**：2006-02-16（档案首次捕获日期） · 目标地域、实际感染规模与涉案损失未在公开样本档案中披露
* **涉事软件与样本**：归档载荷 `Inqtana.tar`（675,840 字节） · 恶意家族 `Inqtana`（`Niqtana`） · 依赖组件 Java 蓝牙栈 `avetanaBT`（`javax/bluetooth`、`javax/obex`、`RFCommConnectionNotifierImpl`、`L2CAPListener`） · 归档 SHA-256：`83e4e13561e93ecbab350b0b8b2f3634f95185fb31876c1282521ba5747af92f` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Inqtana_(Niqtana)_83e4e13561e9_Inqtana (Niqtana).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Inqtana_(Niqtana)_83e4e13561e93ecb.tar`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：扫描周边蓝牙设备并发起近场文件推送

* **行为序列与强迫交互**：
  1. 根据历史家族分析记录，已感染主机在近场蓝牙覆盖范围内通过 Java 蓝牙栈发现邻近可见 Mac 设备，并经由 OBEX 协议主动推送蠕虫副本，从而避开常规互联网下载与浏览器隔离检查路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：依托原生系统蓝牙接收提示完成文件落地

* **行为序列与强迫交互**：
  1. 样本自身不包含自定义诱骗 UI，而是直接借助 macOS 系统原生的蓝牙文件接收与配对提示窗口，利用近场设备信任习惯诱导用户点击接受并运行传入归档。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借助 macOS 系统原生的蓝牙文件传输请求提示（询问用户是否接受来自周边蓝牙设备的文件），样本未附带自绘界面文案。

#### 阶段 3：建立自启动驻留并持续近场扩散

* **行为序列与强迫交互**：
  1. 公开家族资料记录样本借助早期 Mac OS X Java 蓝牙通信接口（RFCOMM/OBEX）完成运行落地并写入 `Launchd` 实现后台自启动，随后以受感染设备为新节点持续向周边蓝牙主机级联传播（未见前端密码框窃密意图）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **蓝牙协议栈集成特征**：`675,840` 字节归档实样共提取出 11,686 条二进制字符串，明确包含 `avetanaBT` Java 蓝牙库路径及 `javax/bluetooth/LocalDevice`、`RemoteDevice`、`RFCommConnectionNotifierImpl.java`、`L2CAPListener` 与 `javax/obex/PasswordAuthentication` 等标准通信与认证接口（其中 `getPassword` 类名属 OBEX 协议层认证接口，并非用户凭据钓鱼界面）。
* **静态分析边界**：当前归档快照内未直接检出独立的 Mach-O 主程序、plist 驻留文件或诱饵 UI 明文，因此 `Launchd` 持久化机制及近场交互流程依据 2006 年公开家族分析档案予以补充还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Inqtana - Virus Wikidot 家族分析索引](http://virus.wikidot.com/inqtana)
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · SHA-256：`83e4e13561e93ecbab350b0b8b2f3634f95185fb31876c1282521ba5747af92f`
  * 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Inqtana_(Niqtana)_83e4e13561e9_Inqtana (Niqtana).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Inqtana_(Niqtana)_83e4e13561e93ecb.tar`
