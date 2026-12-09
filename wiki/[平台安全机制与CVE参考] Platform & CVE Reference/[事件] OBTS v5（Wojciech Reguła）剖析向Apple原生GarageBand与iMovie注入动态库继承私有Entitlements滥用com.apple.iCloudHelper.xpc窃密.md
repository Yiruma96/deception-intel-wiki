# [事件] OBTS v5（Wojciech Reguła）剖析向Apple原生GarageBand与iMovie注入动态库继承私有Entitlements滥用com.apple.iCloudHelper.xpc窃密

* **攻击类型**：原生应用权限继承滥用与隐私绕过 · 借携带私有 Entitlements 且防护配置宽松的 Apple 原生应用实现动态库注入并滥用 iCloud XPC 服务
* **活跃时间与地区**：2022-10（Objective by the Sea v5 披露） · 全球 macOS 终端 · 原文为隐私保护绕过研究与演示，未披露实际在野感染量或涉案金额
* **涉事软件与样本**：Apple 原生应用 `GarageBand`（携带私有 iCloud Entitlement 与 `disable-library-validation` 授权）、`iMovie`（携带私有 iCloud Entitlement 且未启用 Hardened Runtime）、系统 XPC 服务 `com.apple.iCloudHelper.xpc`、macOS 安全机制（`SIP`、`TCC`、`AMFI`、`Hardened Runtime`、`DYLD_INSERT_LIBRARIES`）；无恶意软件样本哈希归档

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：规避 TCC 弹窗并筛选具备私有权限的原生宿主

* **行为序列与强迫交互**：
  1. macOS 通过 SIP 阻止对 Apple 签名进程附加调试器并限制核心系统目录写入，同时由 TCC 严格管控定位、通讯录、日历与提醒事项等隐私资源的访问授权弹窗。
  2. 低权限进程为避免直接申请隐私权限暴露意图，转向扫描本地已安装的 Apple 官方原生应用，筛选同时满足“持有私有 iCloud Entitlements”与“动态库加载校验存在缺口”的宿主目标（研究实证为 `GarageBand` 与 `iMovie`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：依托签名校验宽松缺口实施动态库注入

* **行为序列与强迫交互**：
  1. **GarageBand 路径**：该应用虽携带私有 iCloud 权限，但同时声明了 `disable-library-validation` 授权，允许宿主加载非原始签名方编译的动态库，从而可通过修改或替换其加载的动态库实现代码寄宿。
  2. **iMovie 路径**：该应用同样携带私有 iCloud 权限但未开启 Hardened Runtime 防护，使得基于环境变量 `DYLD_INSERT_LIBRARIES` 的动态库注入仍可生效并进入宿主进程上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：寄生继承宿主私有 Entitlements 并访问 iCloud XPC 服务

* **行为序列与强迫交互**：
  1. 一旦恶意动态库成功加载至 `GarageBand` 或 `iMovie` 进程内部，AMFI 与其他系统校验组件在核验进程权限时仍认可宿主自身的 Apple 签名与私有 Entitlements。
  2. 寄生代码随即使用 C XPC API 主动与系统级服务 `com.apple.iCloudHelper.xpc` 建立通信连接；服务端基于宿主合法身份校验放行请求，并返回当前用户的 iCloud 认证令牌。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：利用窃取令牌零 TCC 弹窗读取多维云端隐私数据

* **行为序列与强迫交互**：
  1. 借助提取到的用户 iCloud 认证令牌，后续逻辑无需触发本地 TCC 隐私授权对话框，即可直接访问并获取用户的定位（Location）、通讯录（Contacts）、日历（Calendar）及提醒事项（Reminders）等核心隐私数据。
  2. 研究人员在演示后向苹果通报上述安全边界问题，促使后续版本针对相关应用（如 `iMovie` 历史修复项）收紧运行时与校验限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **宿主二进制授权配置与 XPC 信任边界特征**：
  * **GarageBand 静态风险特征**：签名授权集中同时存在私有 iCloud 权限与 `com.apple.security.cs.disable-library-validation`，削弱了内核库验证对第三方修改动态库的阻断能力。
  * **iMovie 静态风险特征**：二进制文件携带私有 iCloud 权限却缺少 Hardened Runtime 标志，未阻止启动期注入环境变量对运行上下文的干预。
  * **XPC 服务端信任模型缺陷**：`com.apple.iCloudHelper.xpc` 依赖客户端进程所持有的私有 Entitlements 决定是否授予敏感 iCloud 认证令牌，当宿主进程代码完整性未受完整运行时保护时即产生跨信任边界提权效果。
* **高阶防御与缓解方向**：
  * 对所有持有私有或高敏 Entitlements 的官方与第三方应用强制启用 Hardened Runtime 并禁用 `disable-library-validation`，阻断动态库替换与环境变量注入。
  * 在终端安全监控中重点审计官方签名宿主应用加载非预期路径动态库及异常连接 `com.apple.iCloudHelper.xpc` 的行为，并定期核查账户 iCloud 授权状态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What happens on your Mac, stays on Apple's iCloud?! - OBTS v5 (Wojciech Reguła)](https://objectivebythesea.org/v5/talks/OBTS_v5_wRegu%C5%82a.pdf)
