# [事件] Apple官方SecurityInfoCommand指令规范：全量拉取macOS硬件加密、FileVault与密码合规状态，支撑安全基线遥测与防流氓MDM侦察

* **攻击类型**：高危权限诱导 / 社工诱导降级本地安全基线与流氓 MDM 借 `SecurityInfoCommand` 实施终端防护水位侦察（攻防双面性机制）
* **活跃时间与地区**：2026-06（档案更新）· 全球 · `SecurityInfoCommand` 协议指令覆盖 iOS 4.0+、iPadOS 4.0+、Mac Catalyst 4.0+、macOS 10.7+、tvOS 9.0+、visionOS 1.1+ 与 watchOS 10.0+（原文未披露具体在野感染量或涉案金额）
* **涉事软件与样本**：
  * 官方 MDM 安全查询指令：`SecurityInfoCommand`、`SecurityInfoCommand.Command`、`SecurityInfoResponse`、`Security Info`（关联协议指令：`Rotate FileVault Key`、`Activation Lock Bypass Code`、`Clear Activation Lock Bypass Code`、`Certificate List`、`Restrictions`、`Device Information`、`Declarative Management`）
  * 滥用与诱骗场景：流氓 MDM 描述文件/管理服务端、假技术支持诈骗与盗版软件诱导降级操作
  * 样本哈希与域名：原文未披露具体涉案样本 SHA-256 哈希、签名 TeamID 或恶意 MDM 服务器域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工诱降本地安全基线或诱骗接入流氓 MDM

* **行为序列与强迫交互**：
  1. 在社会工程学攻击分支中，员工或个人 Mac 用户在安装盗版软件或遭遇假技术支持诈骗过程中，被诱导主动削弱本地安全基线，包括关闭系统防火墙、停用 FileVault 磁盘加密或弱化登录密码策略。
  2. 在流氓 MDM 攻击链中，攻击者先通过钓鱼或伪装配置诱导个人 Mac 用户下载安装恶意配置描述文件，将终端注册纳入攻击者控制的 MDM 服务端管理之下。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：MDM 下发 `SecurityInfoCommand` 探测终端安全水位

* **行为序列与强迫交互**：
  1. 流氓 MDM 在完成终端入网后，首轮主动下发标准的 `SecurityInfoCommand` 查询指令（携带 `Command` 字典与必填 `CommandUUID`），通过终端返回的 `SecurityInfoResponse` 全量摸底目标设备的硬件加密级别、密码存在与合规状态、FileVault 启用状态及系统防火墙配置等关键安全指标。
  2. （防御侧对照：正规企业安全运营体系亦依托周期性 `SecurityInfoCommand` 遥测与声明式设备管理状态上报构建基线漂移感知网，一旦捕捉到员工 Mac 本地防火墙、FileVault 或密码策略被社工诱降，立即触发零信任降权与人工核查。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：识别弱防护终端并定制二次投毒载荷

* **行为序列与强迫交互**：
  1. 攻击者分析 `SecurityInfoCommand` 回传的设备安全态情报，精准识别防火墙已关闭、未开启 FileVault 或无强密码保护的弱防护终端。
  2. 根据目标终端防护防线强弱，攻击者决定后续下发勒索载荷、静默窃密木马或进一步配合其他 MDM 配置载荷扩大控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **官方 `SecurityInfoCommand` 协议对象与遥测范围**：
  * **协议对象**：`object SecurityInfoCommand`（用于获取设备安全相关信息的标准 MDM 查询指令，支持 `macOS 10.7+`、`iOS 4.0+`、`iPadOS 4.0+` 等全系列平台）。
  * **必填属性**：
    * `Command`（`SecurityInfoCommand.Command`，Required）：命令字典对象。
    * `CommandUUID`（`string`，Required）：该条指令的唯一标识符。
  * **响应对象**：`object SecurityInfoResponse`（设备处理安全信息查询命令后向 MDM 服务端回传的状态字典）。
  * **关联文档引用**：在 Apple 官方《Deploying software updates using declarative management》与《Managing passcodes》指南中被引用，涵盖硬件加密级别、密码存在性与合规性、FileVault 状态及系统防火墙状态。
* **攻防双面性对抗特征**：
  * 终端若存在非本人所属组织的未知 MDM 注册且伴随高频/入网首轮 `SecurityInfoCommand` 轮询，同时发生本地防火墙关闭或 FileVault 停用等基线突发性降级，属于典型的高危失陷前兆侦察信号。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SecurityInfoCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/securityinfocommand)
