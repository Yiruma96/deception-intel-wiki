# [事件] Android隐私沙盒与最小权限架构（Android 13+权限自撤销self-revoke与系统照片选择器）：对照恶意应用索要全盘权限的意图背离

* **攻击类型**：高危权限诱导 / 意图与权限背离基准分析（对比恶意应用规避系统照片选择器、最小权限原则与权限自撤销机制而强索全盘存储与敏感传感器权限）
* **活跃时间与地区**：2022 年（Android 13 发布）至 2026 年 12 月（覆盖 Android 13 / 14 / 15 及 Privacy Sandbox 演进周期） · 全球范围（Android 生态通用规范；原文为官方隐私架构基准文档，未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：对照基准为 Google Android 操作系统原生隐私与权限机制（`AndroidManifest.xml` 权限声明、Runtime Permissions、Android Photo Picker、Android 13+ `self-revoke` API、Private Space、Package Visibility、Privacy Sandbox on Android）；对抗对象为声明“单图上传/简单认证”却索取全量存储、精准/后台定位、麦克风、摄像头等超范围权限的恶意 Android 应用（原文未披露具体恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：最小化功能宣称与权限声明伪装

* **行为序列与强迫交互**：
  1. 按照 Android 官方隐私架构指南，应用应当在清单文件（`AndroidManifest.xml`）中践行最小权限原则（Minimize permissions），优先评估是否真正需要声明权限；对于仅需存取应用自身私有数据的场景，可直接使用系统提供的应用专属目录（app-specific folder），无需申请任何存储权限。
  2. 在真实恶意诱导场景中，伪装为身份认证、客服工单、图片处理或金融控件的恶意应用，向用户宣称仅需完成“单张图片选取/基础资料提交”等低敏操作，却在后台清单中预先声明超出功能边界的敏感权限集合（如全量媒体/存储访问、定位、录音、相机及包可见性等）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：刻意规避系统照片选择器与沙盒隔离接口

* **行为序列与强迫交互**：
  1. Android 13 引入了系统照片选择器（Android Photo Picker）、通知权限及细分 Wi-Fi 与存储权限，允许用户在不向应用授予任何全盘或全量存储权限的前提下，通过系统选择器按单张精确授权特定媒体文件；Android 14 进一步提供照片和视频的部分访问授权（Partial access to photos and videos）与截屏检测（Screenshot detection）；Android 15 增加了录屏检测（Screen recording detection）、扩展 `IntentFilter` 能力、私密空间（Private space）与局部屏幕共享（Partial screen sharing）。
  2. 与官方推荐范式相反，窃密类恶意应用刻意不调用免存储权限的 Android Photo Picker，也不接受“部分照片访问”模式，而是直接触发运行时权限请求（Runtime permissions），诱导用户授予完整媒体库读取权限；同时尝试绕过自 Android 11 起收紧的包可见性（Package visibility）限制与自 Android 12 起受限的设备标识符（Device identifiers）管控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拒绝最小权限约束并捆绑索取高敏运行时权限

* **行为序列与强迫交互**：
  1. 每个 Android 应用均运行在受限访问沙盒（limited-access sandbox）中，访问沙盒外资源需触发运行时权限授权；Android 指南明确要求仅在绝对必要时才从粗略定位升级为精确定位（precise location），且仅当后台定位服务不可替代时才申请后台定位权限（Background location access），并对定位（location）、麦克风（microphone）与摄像头（camera）三类尤为敏感的信息访问提供清晰说明（Explain access to more sensitive information）。
  2. 对于已完成一次性任务的权限，针对 Android 13 及更高版本构建的合规应用应调用自撤销 API（`self-revoke` APIs）主动撤销不再需要的已授予权限。
  3. 恶意应用则在交互上采取相反路径：在用户无需定位或音视频采集的业务节点强行连续弹出定位、后台定位、麦克风与摄像头权限弹窗，既不提供合规目的说明，也绝不调用 `self-revoke` API 回收冗余权限，通过功能阻断或反复弹窗迫使用户点击授权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：沙盒边界突破后的全量资产与隐私收割

* **行为序列与强迫交互**：
  1. 一旦用户向规避 Photo Picker 的恶意应用授予全盘/全量媒体权限、敏感传感器权限及持久访问权，应用即可在沙盒外合法接口掩护下读取完整相册与媒体文件（如敏感证件照、截图、账单与助记词图片），并借助未撤销的定位、麦克风、摄像头权限持续采集位置轨迹与音视频隐私。
  2. 对照 Android 官方隐私架构清单（Privacy checklist）即可发现此类“功能声明无需全量存储/传感器却拒绝 Photo Picker 与 `self-revoke`”的权限索取背离特征，从而将其识别为潜在高危窃密行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Privacy - Android Developers](https://developer.android.com/privacy)
