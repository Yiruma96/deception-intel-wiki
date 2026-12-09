# [事件] OBTS v6深度拆解macOS后台任务管理（BTM）持久化告警机制、ES遥测事件与MDM描述文件静默豁免规则

* **攻击类型**：macOS 持久化治理与告警规避（BTM Alert & ES Telemetry Evasion） / 伪装合法标识持久化与 MDM 描述文件规则解析分析
* **活跃时间与地区**：2023 年（Objective by the Sea v6 演讲《Demystifying macOS's Background Task Management》披露，作者 Christopher Lopez / Kandji 与 Patrick Wardle / Objective-See Foundation；涵盖 macOS 13.0+ 引入的 BTM 与 ESF 遥测架构） · 全球 macOS 终端 · 定量指标：援引统计显示 2021 年约 90%、2022 年约 80% 的 macOS 恶意软件采用 Launch Items 实现持久化；原文未披露具体战役发案量或涉案金额
* **涉事软件与样本**：系统内部组件与数据库：`backgroundtaskmanagementd`、`BackgroundTaskManagementAgent.app`（`com.apple.BTMNotificationAgent.bundle`）、`BTMProfileService`、`EndpointSecurity.kext`、`libEndpointSecuritySystem.dylib`、`sfltool`、`/var/db/com.apple.backgroundtaskmanagement/BackgroundItems-v8.btm`、`attributions.plist`；分析与演示提及家族及合法软件：`OSX.DazzleSpy`（经 Safari 0-day 部署并写入 `~/Library/LaunchAgents/com.apple.softwareupdate.plist`）、`Zoom`（`us.zoom.ZoomDaemon`，Team ID `BJ4HAAB9B3`）、`Steam`（`com.valvesoftware.steamclean`，Team ID `MXGJJ98X76`）、`Adobe Creative Cloud`（`AGSService`，Team ID `JQ525L2MZD`）、`OverSight`；开源取证与检测工具：`DumpBTM`、`KnockKnock v2.5`、`BlockBlock`、`FileMonitor`；无关联本地下载实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：写入持久化项并仿冒系统或已知可信品牌标识

* **行为序列与强迫交互**：
  1. 绝大多数 macOS 恶意软件（2021 年约 90%、2022 年约 80%）通过写入 `LaunchAgents`、`LaunchDaemons` 或 `PrivilegedHelperTools` 实现开机自启驻留。
  2. 例如通过 Safari 漏洞投递的 `OSX.DazzleSpy` 落地后会在用户目录生成 `~/Library/LaunchAgents/com.apple.softwareupdate.plist`，借仿冒苹果系统更新组件名称混淆用户与管理员对后台任务列表的认知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：BTM 监控捕获注册、触发系统提示与 ES 遥测事件

* **行为序列与强迫交互**：
  1. `backgroundtaskmanagementd` 借助 `FSEventsObserver` 监听持久化目录文件创建与变更事件，提取开发者署名、`TeamIdentifier` 与可执行路径生成 `ItemRecord` 记录并持久化至 `BackgroundItems-v%ld.btm`（同时读取框架内置的 `attributions.plist` 自动识别匹配已知商业应用）。
  2. 系统随即通过持有特权的 `BackgroundTaskManagementAgent.app` 向桌面用户弹出后台任务新增通知或管理员审批框，并在 Endpoint Security 层经 `libEndpointSecuritySystem.dylib` 触发 `ES_EVENT_TYPE_NOTIFY_BTM_LAUNCH_ITEM_ADD`（macOS 13.0+）通知端侧监控代理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：MDM 托管豁免边界与三类 BTM 告警/遥测逃逸路径

* **行为序列与强迫交互**：
  1. 企业级终端管理可通过 MDM 下发 `com.apple.servicemanagement` 描述文件经 `BTMProfileService`（`cpInstallPayload`）匹配标签或团队标识前缀，将指定后台项目归类为 `managed` 托管状态并转为组织托管通知样式。
  2. 在对抗绕过分析中，研究者揭示了三种破坏用户或安全工具可见性的路径：具备高权限时重置 BTM 数据库状态可导致新注册持久化项免于弹窗提示（`should post advisory=false`）；在持久化操作窗口期挂起并终止用户会话中的 `BackgroundTaskManagementAgent` 进程可阻断系统横幅通知投递；此外，若写入持久化的责任进程在内核完成校验前迅速退出，将引发 `EndpointSecurity.kext` 查找进程失败并丢弃 `ES_EVENT_TYPE_NOTIFY_BTM_LAUNCH_ITEM_ADD` 遥测事件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：BTM 序列化库盘点与底层文件创建事件兜底检测

* **行为序列与强迫交互**：
  1. 鉴于短命进程快速退出可能导致 BTM 专属 ES 事件丢失，安全监控需同步订阅底层文件创建事件（如 `ES_EVENT_TYPE_NOTIFY_CREATE`）监控启动目录写入。
  2. 结合 `sfltool dumpbtm` 及基于 `NSKeyedUnarchiver` 设计的开源库 `DumpBTM`（及集成工具 `KnockKnock v2.5`），可在无需 `root` 权限的条件下离线枚举完整 BTM 记录，核对声明品牌与签名 `TeamIdentifier` 是否相符并审计外部来源的 MDM 配置规则。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **BTM 数据库序列化与无特权盘点架构**：`backgroundtaskmanagementd` 将持久化记录以 `ItemRecord` 对象（含 `uuid`、`identifier`、`executablePath`、`teamIdentifier`、`managed`、`disposition`、`associatedBundleIdentifiers` 等属性）经 `NSKeyedArchiver` 保存于 `BackgroundItems-v8.btm`；防御工具可通过加载该文件并调用 `NSKeyedUnarchiver` 触发 `initWithCoder:` 反序列化，无需 `root` 权限即可提取全量后台持久化视图：
```objc
NSData* data = [NSData dataWithContentsOfURL:path options:0 error:NULL];
NSKeyedUnarchiver* keyedUnarchiver = [[NSKeyedUnarchiver alloc] initForReadingFromData:data error:NULL];
Storage* storage = [keyedUnarchiver decodeObjectOfClass:[Storage class] forKey:@"store"];
```
* **Endpoint Security 短命进程丢包缺陷根因**：`backgroundtaskmanagementd` 通过 `submitItemAddToES()` 调用 `ess_notify_btm_launch_item_add()` 经 `downcallNotifyOnly()` 发起内核系统调用；内核模块 `EndpointSecurity.kext` 在 `pdbReadAuditToken()` 中借助 `proc_find` 与 `proc_getexecutablevnode` 获取触发进程路径信息。当发起持久化的进程先于内核解析退出时，`proc_find` 退化返回缺乏可执行 vnode 的 `kernel_task`（PID 0），导致系统返回 `ESRCH`（`No such process`）错误并静默放弃投递 `ES_EVENT_TYPE_NOTIFY_BTM_LAUNCH_ITEM_ADD` 事件。
* **MDM 规则匹配面**：`-[BTMStore checkMDMRulesForRecord:]` 支持按 `BundleIdentifier`、`BundleIdentifierPrefix`、`Label`、`LabelPrefix` 与 `TeamIdentifier` 判定托管规则；一旦宽松的前缀规则被恶意描述文件引入，可掩盖非预期持久化项的正常告警属性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Demystifying macOS's Background Task Management - OBTS v6](https://objectivebythesea.org/v6/talks/OBTS_v6_cLopez_pWardle.pdf)
