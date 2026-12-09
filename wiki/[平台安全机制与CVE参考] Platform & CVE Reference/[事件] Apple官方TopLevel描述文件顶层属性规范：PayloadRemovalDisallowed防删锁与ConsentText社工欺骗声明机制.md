# [事件] Apple官方TopLevel描述文件顶层属性规范：PayloadRemovalDisallowed防删锁与ConsentText社工欺骗声明机制

* **攻击类型**：高危权限诱导 · 恶意 `.mobileconfig` 配置描述文件顶层声明社工欺骗与防卸载锁定
* **活跃时间与地区**：2026-06（档案整理收录时间；`TopLevel` 规范适用 iOS 4.0+、iPadOS 4.0+、Mac Catalyst 4.0+、macOS 10.7+、tvOS 9.0+、visionOS 1.0+、watchOS 1.0+，其中 `PayloadRemovalDisallowed` 在 macOS 10.15+ 具备特定锁定约束，`TargetDeviceType` 适用 iOS 12.2+ / macOS 10.15+ 等） · 全球 · 原始技术规范未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：Apple 配置描述文件顶层对象 `object TopLevel`（`.mobileconfig`，`PayloadType: Configuration`，`PayloadVersion: 1`）；核心滥用属性：`ConsentText`（`TopLevel.ConsentText` 多语言协议文本字典）、`PayloadRemovalDisallowed`（`boolean`，默认 `false`）、`PayloadDisplayName`、`PayloadDescription`、`PayloadOrganization`、`PayloadScope`（`System` / `User`）、`TargetDeviceType`（`0`–`6`）、`EncryptedPayloadContent`、`DurationUntilRemoval` / `RemovalDate`；支持通道：`Device channel`（iOS、macOS、Shared iPad、tvOS、visionOS、watchOS）、`User channel`（macOS、Shared iPad）、`Allow manual install`（iOS、macOS、tvOS、visionOS、watchOS）、`Allowed in user enrollment`（iOS、macOS、visionOS）；未披露具体恶意样本哈希或涉诈域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造带有伪装协议与防删锁的恶意 `.mobileconfig`

* **行为序列与强迫交互**：
  1. 广告劫持软件或流氓 MDM 在生成恶意 `.mobileconfig` 描述文件时，在顶层字典 `TopLevel` 中写入高度拟真的展示元信息与控制属性。
  2. 利用 `ConsentText`（`TopLevel.ConsentText`）按 IETF BCP 47 语言标识符（如 `en`、`jp`）及可选 `default` 键填充伪装成官方安全声明或合规协议的多语言文本，并配合自定义 `PayloadDisplayName`、`PayloadDescription` 与 `PayloadOrganization`（声明提供方组织名）用于系统详情页展示。
  3. 将 `PayloadRemovalDisallowed` 设为 `true`（注：Apple 官方文档标注该字段生效条件为 `Requires a supervised device`，在 macOS 10.15+ 仅作用于手动安装的描述文件且未附带移除密码 Payload 时需管理员鉴权移除；在 macOS 10.15 之前可阻止管理员删除 MDM 描述文件；而在 macOS 10.15+ 及 iOS 上用户及管理员均无法移除 MDM 描述文件）。
  4. 可选配置 `TargetDeviceType`（如 `1` 对应 iPhone/iPad/iPod Touch，`5` 对应 Mac）以在 iOS 交互安装时避免弹出多目标设备选择插页提示，也可通过 `EncryptedPayloadContent` 加密内部载荷数组。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原旧档案指出攻击者常以假冒浏览器升级或网络插件安装文字进行引流，并在 `TopLevel.ConsentText` 中写入伪装成「Apple 安全中心 / 运营商官方认证 / 企业 IT 合规声明」口吻的声明（例如提示「点击安装以完成 macOS 网络证书官方校验」），以消解受害者防备（Apple 官方文档本身未披露实际在野样本话术原文）。

#### 阶段 2：诱导打开描述文件并触发系统强制同意弹窗

* **行为序列与强迫交互**：
  1. 攻击者利用 `TopLevel` 支持手动安装（`Allow manual install: iOS, macOS, tvOS, visionOS, watchOS`）的特性，将恶意 `.mobileconfig` 投递给受害者。
  2. 受害者双击或从下载页打开描述文件时，依据 Apple 官方规范，只要存在 `ConsentText`，系统**总是（always）在对话窗中展示该同意协议**，用户必须先点击同意才可继续安装流程。
  3. 系统依据用户语言偏好顺序（macOS）或当前系统语言（iOS）匹配本地化文案，依次回退至 `default`、`en` 或首个可用条目；且当用户区域设置未命中任何条目且缺少 `default` 时系统不会发出警告提示。
  4. 受害者看到弹窗中极具迷惑性的权威措辞及详情页（Detail screen）中的 `PayloadOrganization` / `PayloadDisplayName`，误以为系官方或企业合规步骤，随即输入管理员密码或锁屏密码批准安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 系统安装界面先展示详情页中的 `PayloadDisplayName`、`PayloadDescription` 与 `PayloadOrganization`，随后弹出强制确认框呈现完全由文件制作者自定义填入的 `ConsentText` 协议内容；原旧档案描述攻击者即借该机制伪造官方背书促使受害者输入密码授权。

#### 阶段 3：载荷落地生效并引发浏览器或网络异常

* **行为序列与强迫交互**：
  1. 描述文件安装完毕后，`PayloadContent` 内的恶意配置项按 `PayloadScope`（`System` 或 `User`）写入系统或用户钥匙串及对应配置域。
  2. 受害者终端出现诸如浏览器主页被强制锁定、网络代理/DNS/证书被接管等持久化异常行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统设置防移除锁定导致持续滞留

* **行为序列与强迫交互**：
  1. 受害者察觉异常后前往「系统设置 > 描述文件」尝试手动清除恶意配置。
  2. 受 `PayloadRemovalDisallowed=true` 机制制约，若配置包含未知的移除密码且用户无法提供，则直接无法删除该描述文件；在特定条件与系统版本下还表现为移除操作受阻或移除按钮置灰失效、强制要求额外认证，导致受害者难以自助解除劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **顶层配置属性与交互/权限约束（摘自 Apple Developer `TopLevel` 官方文档）**：
  * `PayloadType` (`string`, Required)：固定值 `Configuration`
  * `PayloadVersion` (`integer`, Required)：固定值 `1`
  * `PayloadIdentifier` (`string`, Required)：反向 DNS 样式唯一标识符（如 `com.example.myprofile`），系统据此判断替换现有配置还是新增配置
  * `PayloadUUID` (`string`, Required)：全局唯一标识符
  * `PayloadContent` (`[TopLevel.PayloadContentItem]`, Required)：载荷字典数组；若使用 `EncryptedPayloadContent` (`data`) 加密载荷则不出现此键
  * `ConsentText` (`TopLevel.ConsentText`)：按 IETF BCP 47 语言代码及可选 `default` 键组织的字典；安装前必显弹窗要求用户同意，且回退链为 `精确匹配 -> default -> en -> 首个可用本地化`
  * `PayloadDisplayName` (`string`)、`PayloadDescription` (`string`)、`PayloadOrganization` (`string`)：展示于描述文件详情屏幕的人类可读名称、说明与提供组织名称
  * `PayloadRemovalDisallowed` (`boolean`, Default `false`)：设为 `true` 时除非提供移除密码否则禁止用户删除（标注 `Requires a supervised device`；macOS 10.15+ 仅作用于手动安装描述文件，无移除密码载荷时移除需管理员授权；macOS `<10.15` 阻止管理员移除 MDM 描述文件；macOS 10.15+ 与 iOS 禁止用户/管理员移除 MDM 描述文件）
  * `PayloadScope` (`string`, Possible Values: `System, User`)：控制安装至系统域或用户域（影响钥匙串等存储位置；VPN 等载荷可按需自动跨作用域安装）
  * `TargetDeviceType` (`integer`, Default `0`, Possible Values: `0–6`)：`0` 未指定、`1` iPhone/iPad/iPod Touch、`2` Apple Watch、`3` HomePod、`4` Apple TV、`5` Mac、`6` Vision Pro；iOS 交互安装指定目标平台可跳过多目标选择提示弹窗
  * `DurationUntilRemoval` (`number`) / `RemovalDate` (`date`) / `PayloadExpirationDate` (`date`)：控制自动移除时间或提示更新日期

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TopLevel | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/toplevel)
