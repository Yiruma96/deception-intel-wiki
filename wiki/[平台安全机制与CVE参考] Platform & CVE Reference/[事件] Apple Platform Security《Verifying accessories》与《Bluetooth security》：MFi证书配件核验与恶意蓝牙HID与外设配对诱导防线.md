# [事件] Apple Platform Security《Verifying accessories》与《Bluetooth security》：MFi证书配件核验与恶意蓝牙HID与外设配对诱导防线

* **攻击类型**：外设接入认证边界与近场蓝牙配对诱导（MFi 硬件认证 IC 权限隔离机制与通用蓝牙 HID 外设点击配对后模拟键入命令攻击面）
* **活跃时间与地区**：Apple Platform Security 官方技术规范（原档案归档时间 2024 年 12 月），适用支持 `Thunderbolt`、`Lightning`、`USB-C` 及蓝牙 `4.1`/`4.2+` 的全球 Apple 设备（涵盖 `iOS 9+`、`iPadOS 13.1+`、`macOS 10.12+`、`tvOS 9+`、`watchOS 2+` 等）；原文为官方安全架构文档，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：涉及硬件与协议组件包括 `MFi` 授权认证集成电路（authentication `IC`）、`iPod Accessories Protocol (iAP)`、`MFi-SAP (Secure Association Protocol)`（`AES-128 CTR` + `ECDH Curve25519` + `1024-bit RSA` / `STS` 协议）、`AirPlay` 与 `CarPlay`、`Bluetooth Classic (BR/EDR)` 与 `Bluetooth Low Energy (BLE)`、`ECDHE`、`AES-CCM`、`HMAC-SHA-256`、`AES-CTR`、`AES-CMAC`、`P-256` 椭圆曲线及通用蓝牙 `HID` 输入外设协议；无特定恶意样本 SHA-256/MD5 哈希或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MFi 硬件证书核验与未认证外设的能力降级基线

* **行为序列与强迫交互**：
  1. 本条目综合 Apple 官方《Verifying accessories for Apple devices and services》与《Bluetooth security》安全规范并结合近场蓝牙外设诱导威胁场景整理，原文未披露具体真实受害者案件或特定在野话术。
  2. 依据《Verifying accessories》，`MFi` 授权计划向经审验的配件厂商开放 `iAP` 协议及专用硬件组件。当 MFi 配件通过 `Thunderbolt`、`Lightning`、`Bluetooth` 或特定设备上的 `USB-C` 与 `iPad`、`iPhone` 或 `Apple Watch` 通信时，必须执行严格的双向加密核验：
     - 配件先向 Apple 设备发送由 Apple 颁发的证书以供校验；
     - Apple 设备验证证书后下发加密挑战（challenge），配件必须返回签名响应（signed response），全过程由 Apple 向核准厂商提供的定制集成电路（`IC`）透明完成。
  3. 仅通过核验的 MFi 配件可请求高级传输能力与功能权限（例如通过 Thunderbolt 传输数字音频流或通过蓝牙获取位置信息）；若配件不支持该硬件认证，其访问权限将被严格限制为**模拟音频及极少数基于串口（`UART`）的基础音频播放控制指令**。
  4. `AirPlay` 接收端与 `CarPlay` 视频流亦复用该认证 IC 与 `MFi-SAP` 协议：采用 `ECDH`（`Curve25519`）交换临时密钥，通过认证 IC 内的 `1024-bit RSA` 密钥在 `Station-to-Station (STS)` 协议框架下完成签名，并以 `AES-128 CTR` 模式加密通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：蓝牙双模安全配对架构与近场外设广播伪装诱导

* **行为序列与强迫交互**：
  1. 依据《Bluetooth security》，Apple 设备同时支持传统蓝牙（`Bluetooth Classic, BR/EDR`）与低功耗蓝牙（`Bluetooth Low Energy, BLE`），两者的安全模型均涵盖六项核心特性：
     - **配对（Pairing）**：基于 `P-256` 椭圆曲线（BLE 配合 FIPS 认证 `AES-CMAC`）生成共享密钥；
     - **绑定（Bonding）**：将配对密钥存储于 `iOS`、`iPadOS`、`macOS`、`tvOS` 与 `watchOS` 的安全位置以供后续信任重连；
     - **认证（Authentication）**：Classic 使用 FIPS 认证 `HMAC-SHA-256` 与 `AES-CTR`，BLE 使用 FIPS 认证算法核验双方密钥一致性；
     - **加密与消息完整性（Encryption & Integrity）**：均在控制器层执行 `AES-CCM` 加密与防伪造校验；
     - **防被动窃听**：通过 `ECDHE` 临时密钥交换防护；
     - **防中间人攻击（MITM）**：提供数值比对（numerical comparison）或密钥输入（passkey entry）两种用户辅助数字校验方式；同时，**所有配对（包括全部非 MITM 配对模式）均强制要求用户响应确认**（自蓝牙 `4.1`/`4.2` 起覆盖 `iMac Late 2015+`、`MacBook Pro Early 2015+`、`iPhone 6+` 等设备；`iOS 13` / `iPadOS 13.1+` 下的 BLE 还支持使用身份解析密钥定期轮换私有地址的 `Address randomization` 及跨传输通道密钥派生 `cross-transport key derivation`）。
  2. 正因为通用蓝牙 `HID`（键盘/鼠标）协议层无需 MFi 认证 IC 即可按标准蓝牙协议向主机请求配对，在近场物理渗透与公共场所攻击中，攻击者可借助便携蓝牙 HID 注入设备广播常见外设名称，诱导目标 Mac 或移动设备弹出系统蓝牙配对确认框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：用户误点确认配对建立可信蓝牙键盘通道

* **行为序列与强迫交互**：
  1. 当系统蓝牙配对确认窗弹出后，受害者可能误以为是周边自身携带的无线外设或公共会议室设备发起连接，进而在系统界面点击“连接/配对”完成用户响应确认。
  2. 一旦用户确认配对（尤其在未启用严格数值比对的非 MITM 常见外设配对模式中），攻击设备即与受害终端完成 `Bonding` 绑定并被操作系统视为合法外接输入键盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：连接瞬间的 `HID` 高速按键注入与终端命令落地

* **行为序列与强迫交互**：
  1. 既有攻防档案指出，配对成功瞬间，恶意蓝牙 HID 设备无需任何物理 USB 插接，即可直接向受害 Mac 模拟发送系统快捷键（如呼出 Spotlight 并启动 `Terminal`）。
  2. 随后设备以极高键入速率自动注入单行 Shell 下载执行命令（如 `curl`/`bash` 载荷），实现近场“零触碰物理落地”；而对于已启用 MFi 严格鉴权的专有总线通道，未认证设备则无法越过模拟音频与基础 `UART` 控制边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Verifying accessories for Apple devices and services - Apple Support](https://support.apple.com/guide/security-pdf/verifying-accessories-sec70a4f377d/web)
  * [Bluetooth security - Apple Support](https://support.apple.com/guide/security-pdf/bluetooth-security-sec82597d97e/web)
