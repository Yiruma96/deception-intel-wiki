# [事件] Apple官方DeviceLockCommand与EraseDeviceCommand指令规范：流氓MDM远端瞬时锁机与毁证抹盘勒索双原语

* **攻击类型**：高危权限诱导 · 流氓 MDM 描述文件诱导注册与远端瞬时锁机、全盘擦除勒索双原语
* **活跃时间与地区**：2026-06 归档（`DeviceLockCommand` 支持 iOS 4.0+ / iPadOS 4.0+ / Mac Catalyst 4.0+ / macOS 10.7+ / visionOS 2.0+ / watchOS 10.0+；`EraseDeviceCommand.Command` 支持 iOS 4.0+ / iPadOS 4.0+ / Mac Catalyst 4.0+ / macOS 10.7+ / tvOS 10.2+ / visionOS 1.1+ / watchOS 10.0+） · 全球 · 无具体发案量、感染量或涉案金额披露（属官方 MDM 指令安全风险解析）
* **涉事软件与样本**：Apple 官方 MDM 指令对象 `DeviceLockCommand`（必填属性：`Command` [`DeviceLockCommand.Command`]、`CommandUUID` [`string`]；关联响应：`DeviceLockResponse`）与 `EraseDeviceCommand.Command`（`RequestType`: `EraseDevice`；可选属性：`ObliterationBehavior` [`Default`, `DoNotObliterate`, `ObliterateWithWarning`, `Always`，macOS 12+]、`PIN` [6 位 Find My PIN，macOS 10.8+]、`DisallowProximitySetup` [iOS/iPadOS 11.3+]、`PreserveDataPlan` [iOS/iPadOS 11+ / watchOS 10+]、`RequestRequiresNetworkTether`、`ReturnToService` [iOS/iPadOS 17+ / tvOS 18+ / visionOS 26+]；关联响应：`EraseDeviceResponse`）；无具体恶意样本包名、开发者、C2 或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假借软件激活或办公准入诱骗安装 MDM 描述文件

* **行为序列与强迫交互**：
  1. 在针对个人消费者与小微企业的流氓 MDM、假租机或假企业签软件诈骗场景中，诈骗团伙常以免费激活专业软件或低价云办公准入等名义为饵，诱导目标在个人 Mac、iPhone 或 iPad 上下载 `.mobileconfig` 描述文件。
  2. 受害者在系统设置中批准安装包含完整访问权限（`AccessRights`）的恶意 MDM 描述文件后，设备立即受控于攻击者的 MDM 服务端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：设备回传在线状态后下发 `DeviceLockCommand` 瞬时锁机

* **行为序列与强迫交互**：
  1. MDM 注册完成后，目标设备向攻击者服务端回传在线状态。
  2. 攻击者无需用户二次确认，即可下发 `DeviceLockCommand`（携带 `Command`: `DeviceLockCommand.Command` 与 `CommandUUID`），远程并立即锁定目标设备（覆盖 macOS 10.7+ 与 iOS 4.0+ 等多平台），并在锁屏界面设置解锁 PIN 与勒索提示信息以逼迫受害者付款。
  3. 依据 Apple 官方《Handling NotNow status responses》关联机制，该指令在特定状态下亦可迅速生效，完成整机锁死控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拒付或强行脱困时下发 `EraseDeviceCommand` 抹除全盘

* **行为序列与强迫交互**：
  1. 当受害者尝试重启、强行脱困、报警或拒绝支付赎金时，攻击者可直接下发 `EraseDeviceCommand.Command`（`RequestType` 固定为 `EraseDevice`）远程立即擦除整机数据。
  2. 在 macOS 12 及以上版本且搭载 Apple M1 芯片或 Apple T2 安全芯片的 Mac 上，该指令默认调用「抹掉所有内容和设置」（Erase All Content and Settings, EACS）；设备先执行预检并回传 `EraseDeviceResponse`（`Acknowledged` 或 `Error`），若 EACS 无法执行，则按 `ObliterationBehavior` 字段（`Default`、`DoNotObliterate`、`ObliterateWithWarning`、`Always`）决定是否回退至 macOS 11.x 行为强制整盘抹除（obliteration）。
  3. 在 macOS 10.8+ 上该指令还支持附带 6 位 Find My `PIN`；在 iOS/iPadOS 侧可配合 `DisallowProximitySetup`（重启后跳过近距离设置）、`PreserveDataPlan`（保留 eSIM 流量套餐）、`RequestRequiresNetworkTether`（要求网络直连）及 `ReturnToService` 等参数控制擦除后状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：描述文件落地前权限位掩码核验与阻断

* **行为序列与强迫交互**：
  1. 由于锁机与抹盘均属于合法 MDM 协议内的最高破坏力管理原语，一旦 MDM 注册成功，端侧本地拦截窗口将大幅缩窄。
  2. 端侧安全检测引擎需在用户打开包含 MDM 载荷的 `.mobileconfig` 文件时，预先解析其 `AccessRights` 访问权限位掩码；一旦检测到包含远程锁机或设备擦除权限且不属于企业合法受控白名单，应在系统设置安装确认环节前执行强阻断与风险提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DeviceLockCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/devicelockcommand)
  * [EraseDeviceCommand.Command | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/erasedevicecommand/command-data.dictionary)
