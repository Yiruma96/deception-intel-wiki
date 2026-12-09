# [事件] OBTS v3（Sarah Edwards）《Exploring macOS with APOLLO》构建TCC.db、QuarantineEventsV2、ExecPolicy与knowledgeC取证关联图谱

* **攻击类型**：macOS 多数据库行为关联与权限/执行溯源取证框架（用于端侧诱骗与高危授权事件时间线重建）
* **活跃时间与地区**：Objective by the Sea v3 公开披露（旧档案标注时间：2020-03） · 全球 macOS / iOS 取证分析环境 · 开源框架 APOLLO 模块总量已从 165 个扩充至超过 200 个（覆盖 macOS 10.13 及更高版本，并联动 Android/iOS 开源取证生态）
* **涉事软件与样本**：核心开源取证框架为 APOLLO（*Apple Pattern of Life Lazy Output'er*，`github.com/mac4n6/APOLLO`），配套工具包含 `iLEAPP`、`ALEAPP` 与 BlackBag `BlackLight`；核心分析库涵盖用户级与系统级 `TCC.db`、`com.apple.LaunchServices.QuarantineEventsV2`、`ExecPolicy`、`KextPolicy`、`knowledgeC.db`、`CurrentPowerlog.PLSQL`、`netusage.sqlite`、`interactionC.db` 及通知中心数据库；演示用例涉及 AirDrop（`sharingd`）传图与视频打开事件；原文未披露具体恶意样本哈希或本地样本归档。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：终端交互、文件入站与活跃上下文记录

* **行为序列与强迫交互**：
  1. 演讲者（Sarah Edwards）指出 macOS 端侧活动会在系统多套孤立 SQLite 数据库中同步留痕，并以通过 AirDrop（`sharingd`）从 iPhone 向 Mac 发送并打开演示视频作为跨库关联示例。
  2. 在应用运行及交互期间，系统在活动记录与电源日志中持续登记前台活跃进程（Front Most App）、用户交互意图及合盖/空闲状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本报告为取证关联架构解析，未涉及具体施害方诱骗文本）。

#### 阶段 2：隔离来源记录与执行策略评估

* **行为序列与强迫交互**：
  1. 外部传入或下载的文件经由 LaunchServices 写入隔离事件记录（`QuarantineEventsV2`），保留传输来源与触发进程关联信息。
  2. 当相关程序或内核扩展首次加载运行时，系统同步将安全测量与策略扫描结果写入 `ExecPolicy` 与 `KextPolicy` 记录，为溯源可执行载荷落地提供时间锚点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：TCC 隐私授权决策与前后台上下文对齐

* **行为序列与强迫交互**：
  1. 当应用请求受保护的隐私资源或系统级权限时，授权状态变更分别记录于用户级与系统级 `TCC.db`。
  2. 将 `TCC.db` 授权时间点与电源日志中的前台焦点状态及用户空闲状态对齐，可识别是否存在非交互式静默授权或后台进程抢占诱导窗口的异常情形。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：APOLLO 跨库时间戳统一关联与全链还原

* **行为序列与强迫交互**：
  1. 取证人员通过 Python 3 驱动的 APOLLO 模块化查询框架，按三大核心维度汇总端侧痕迹：应用使用与前台上下文（`knowledgeC.db`、`CurrentPowerlog.PLSQL`）、文件来源与执行评估（`QuarantineEventsV2`、`ExecPolicy`、`KextPolicy`）以及权限决策与网络/通知状态（`TCC.db`、`netusage.sqlite`、通知库）。
  2. 借助统一关联时间戳将各模块查询结果整合输出为 CSV、JSON 或 KMZ 格式，完整拼合端侧操作与权限获取的时间轴全貌。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Exploring macOS with APOLLO (TCC/Quarantine/ExecPolicy Forensics) - OBTS v3](https://objectivebythesea.org/v3/talks/OBTS_v3_sEdwards.pdf)
