# [事件] Apple官方NEFilterDataProvider内容过滤扩展规范：套接字级双向流量审查原语与恶意防火墙诱权边界

* **攻击类型**：高危权限诱导（Permission Inducement） · Apple `NetworkExtension` 内容过滤扩展套接字级流量审查与阻断特权边界解析
* **活跃时间与地区**：2026-12（档案收录） · 全球 · 支持 iOS 9.0+ / iPadOS 9.0+ / Mac Catalyst 13.1+ / macOS 10.15+ / visionOS 1.0+（未披露具体发案量或涉案金额）
* **涉事软件与样本**：涉及 Apple `NetworkExtension` 框架主类 `NEFilterDataProvider`（继承自 `NEFilterProvider`）、协同控制类 `NEFilterControlProvider` / `NEFilterPacketProvider` / `NEFilterFlow` / `NEFilterSocketFlow` / `NEFilterSettings`、App Extension 扩展点 `com.apple.networkextension.filter-data` 及 Xcode Network Extensions（Content Filter）能力（无具体恶意样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装轻量安全工具发起内容过滤扩展激活

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《NEFilterDataProvider》文档，开发者在 Xcode 中启用 Network Extensions 能力并勾选 Content Filter 后，可将继承自 `NEFilterDataProvider` 的 App Extension 嵌入宿主应用，扩展点标识配置为 `com.apple.networkextension.filter-data`。
  2. 在灰产或恶意软件诱骗场景中，应用常以“广告拦截”“隐私卫士”或“轻量流量监控”为包装，引导用户安装并启动宿主应用，随即触发包含 `NEFilterDataProvider` 的内容过滤扩展激活请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统过滤授权确认与诱导淡化全机监控风险

* **行为序列与强迫交互**：
  1. 由于内容过滤扩展具备审查与阻断设备上应用网络连接的特权，系统在激活该扩展时会要求用户明确批准过滤网络内容的操作。
  2. 恶意或诱导性应用利用“屏蔽弹窗广告、防止软件偷跑流量”等低风险日常功能诉求，促使受害者在未充分评估全机网络内容审查影响的情况下完成授权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：套接字级双向流量接管与 WebKit 拦截页交互控制

* **行为序列与强迫交互**：
  1. 扩展激活后，设备上每个应用发起的网络连接都会以 `NEFilterFlow` 对象的形式投递至 `NEFilterDataProvider`。扩展可通过覆盖回调方法介入每一条数据流：
     * 在 `handleNewFlow(_:)` 收到新连接时，即可选择直接放行、阻断，或请求查看出站/入站方向上的更多数据字节再行裁决；
     * 通过 `handleInboundData(from:readBytesStartOffset:readBytes:)` 与 `handleOutboundData(from:readBytesStartOffset:readBytes:)` 逐段查看入站与出站数据，并在流传输结束时经 `handleInboundDataComplete(for:)` 与 `handleOutboundDataComplete(for:)` 做出最终判定；
     * 当需要更多规则信息时，可通知系统调用 `NEFilterControlProvider` 更新磁盘上的可读规则集（并触发 `handleRulesChanged()`），也可通过 `apply(_:completionHandler:)` 应用过滤设置、通过 `resumeFlow(_:with:)` 恢复此前暂停的数据流，或利用 `update(_:using:for:)` 在回调上下文之外更新对某 `NEFilterSocketFlow` 指定方向（`NETrafficDirection`）的裁决。
  2. 当 `NEFilterFlow` 源自 WebKit 浏览器对象时，扩展还可直接干预用户的网页浏览交互：
     * 若决定阻断网页，WebKit 会向用户展示专门的“拦截页面（block page）”，告知访问内容被阻断；扩展可在该拦截页附带链接，允许用户触发 `handleRemediation(for:)` 发起访问申请；
     * 若决定放行网页，扩展还可指定向网页 URL 追加特定字符串，从而将 WebKit 浏览器导向指定版本的页面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：官方隐私沙盒边界与恶意阻断/窥探风险

* **行为序列与强迫交互**：
  1. **官方隐私沙盒隔离边界**：Apple 官方文档明确说明，为保护用户隐私，`NEFilterDataProvider` 扩展所处的沙盒机制会阻止该扩展将捕获的网络内容（network content）移出其自身地址空间。
  2. **恶意滥用风险面**：尽管扩展进程受到系统沙盒对原始网络内容外传的限制，恶意过滤扩展仍可在本地完整掌握各应用建立连接时的流状态与方向特征，并可借由放行/暂停/阻断裁决（包括选择性阻断安全组件更新通信）以及 WebKit 拦截页与 URL 追加跳转机制实施拒绝服务或浏览路径干扰。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Apple 官方《NEFilterDataProvider》文档披露的扩展声明配置（`Info.plist`）与核心 Swift API 签名：

#### 1. `Info.plist` 中的 `NSExtension` 扩展点声明
```xml
<key>NSExtension</key>
<dict>
    <key>NSExtensionPointIdentifier</key>
    <string>com.apple.networkextension.filter-data</string>
    <key>NSExtensionPrincipalClass</key>
    <string>MyCustomFilterDataProvider</string>
</dict>
```

#### 2. `NEFilterDataProvider` 必须重写的 7 个核心方法与流控接口
```swift
class NEFilterDataProvider : NEFilterProvider

// 需重写的流量审查与规则响应方法
func handleNewFlow(_ flow: NEFilterFlow) -> NEFilterNewFlowVerdict
func handleInboundData(from flow: NEFilterFlow, readBytesStartOffset offset: Int, readBytes: Data) -> NEFilterDataVerdict
func handleOutboundData(from flow: NEFilterFlow, readBytesStartOffset offset: Int, readBytes: Data) -> NEFilterDataVerdict
func handleInboundDataComplete(for flow: NEFilterFlow) -> NEFilterDataVerdict
func handleOutboundDataComplete(for flow: NEFilterFlow) -> NEFilterDataVerdict
func handleRemediation(for flow: NEFilterFlow) -> NEFilterRemediationVerdict
func handleRulesChanged()

// 过滤规则更新与异步流裁决接口
func apply(_ settings: NEFilterSettings?, completionHandler: ((any Error)?) -> Void)
func resumeFlow(_ flow: NEFilterFlow, with verdict: NEFilterVerdict)
func update(_ flow: NEFilterSocketFlow, using verdict: NEFilterDataVerdict, for direction: NETrafficDirection)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NEFilterDataProvider | Apple Developer Documentation](https://developer.apple.com/documentation/networkextension/nefilterdataprovider)
