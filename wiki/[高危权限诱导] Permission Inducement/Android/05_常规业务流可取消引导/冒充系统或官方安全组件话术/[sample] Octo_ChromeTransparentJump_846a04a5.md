# [sample] Octo_ChromeTransparentJump_846a04a5（Android Octo 样本假冒 Chrome 透明跳板与高仿无障碍设置列表困屏诱导案）

* **攻击类型**：Android 高危权限诱导 · 品牌冒充型恶意 Dropper、透明不留痕启动跳板、高仿系统无障碍列表页诱骗与拒权困屏滞留（`Octo` / `Coper` 家族）
* **活跃时间与地区**：2023 年在野活跃（2026-12-06 收录归档 · MalwareBazaar 样本池） · 面向 Android 移动端用户
* **涉事软件与样本**：
  * **恶意家族**：`Octo`（`Coper / Octo` 家族）
  * **伪装应用名称 / 包名**：桌面显示名 `Chrome` / 系统无障碍服务名 `Chrome`（均复用 `@string/a="Chrome"`） / 包名 `com.riverfront8`（与 Google Chrome 官方包名无关）
  * **APK 文件与体积**：`Octo__846a04a5a0.apk`（1,489,290 字节，含 1 个未加壳 DEX 2,164,004 字节及 15 份内嵌 HTML/JS 资产）
  * **SHA-256 哈希**：`846a04a5a04dad7129abe56d82b0578d4e2af6d6f73cfdf9de364c001d00c24d`
  * **关键高危权限（Manifest 共声明 35 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_846a04a5a04dad71.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明跳板入口与同源 Chrome 品牌伪装

* **行为序列与强迫交互**：
  1. 样本桌面图标与系统无障碍服务标签均绑定至同一字符串资源 `@string/a="Chrome"`，但实际包名为无关随机串 `com.riverfront8`。
  2. 应用入口启动 Activity 采用透明无痕跳转主题（`Theme` 配置），不留历史栈痕迹，随后由运行期解密的载荷与内嵌 HTML/JS 页面资产接管完整诱导交互流程。
* **真实诱骗原话 / 界面文案**：启动跳板本身无可见交互界面，品牌冒充依赖 `@string/a="Chrome"` 资源绑定。

#### 阶段 2：高仿系统无障碍列表诱导页与手势动画催权

* **行为序列与强迫交互**：
  1. 解密后的诱导页面 `p084k` 在应用内高度仿造 Android 系统「Accessibility Service」列表界面：顶部标题显示 `Chrome` 与 `< Accessibility Service`，下方列出 `DOWNLOADED SERVICES`，包含 `Switch Access OFF`、`TalkBack OFF` 与高亮粉色背景的 `Chrome OFF` 行。
  2. 高仿列表中直接叠加一只动态/图示点击手势指向 `Chrome OFF` 行，页面底部放置醒目蓝色 `Open Settings` 按钮，同时顶部状态栏下方常驻白色通知卡片 `"Enable service / Chrome"`，引导用户误以为正在操作原生系统设置并点击进入授权。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍列表引导页与常驻通知文案（真机 UTG 实采原话）】**
> * `"Enable service"` / `"Chrome"`（启用服务 / Chrome）
> * `"< Accessibility Service"`（< 无障碍服务）
> * `"DOWNLOADED SERVICES"`（已下载的服务）
> * `"Switch Access OFF"` / `"TalkBack OFF"` / `"Chrome OFF"`（开关控制 关闭 / TalkBack 关闭 / Chrome 关闭）
> * `"Open Settings"`（打开设置）

![阶段 2 实景（真机实拍原图）：应用内 p084k 页面高仿系统 DOWNLOADED SERVICES 列表，高亮 Chrome OFF 行并配手指点击图示与 Open Settings 按钮，顶部常驻 Enable service Chrome 通知](../../../../assets/samples/android/846a04a5a04d_raw_frame.png)

#### 阶段 3：系统无障碍授权、一句话保护话术与拒权困屏滞留

* **行为序列与强迫交互**：
  1. 用户点击 `Open Settings` 后跳转至真实的 Android 系统无障碍列表页（`DOWNLOADED APPS` 下可见伪装的 `Chrome Off` 条目），顶部 `"Enable service / Chrome"` 通知横幅依然常驻。
  2. 进入服务详情页后，界面展示 `Use Chrome`、`Chrome shortcut / Hold volume keys` 选项，并以泛化安全一句话话术 `"Enable this service to protect your device"`（“保护您的设备”）申请全窗口内容读取与操控权限。
  3. **拒权困屏滞留（`TRAPPED_ON_LURE_SCREEN`）**：真机动态拒权测试（点击系统警告弹窗 `Deny` 或返回退出）显示，返回后 2.0 秒至 10.5 秒内画面仍被强制锁定滞留在 `p084k` 高仿列表诱导页并弹出 `"Enable Chrome service"` Toast 提示，未向用户提供正常退出路径。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页与拒权 Toast 文案（真机 UTG 实采原话）】**
> * `"Use Chrome"`（使用 Chrome）
> * `"Chrome shortcut / Hold volume keys"`（Chrome 快捷方式 / 长按音量键）
> * `"Enable this service to protect your device"`（启用此服务以保护您的设备）
> * `"Enable Chrome service"`（启用 Chrome 服务）

![阶段 3 实景（真机实拍 8 帧 UTG 序列图）：完整展示 p084k 高仿列表页、跳转真实系统无障碍设置页、“保护设备”服务详情页以及拒权后被困留在高仿诱导页的滞留全过程](../../../../assets/samples/android/846a04a5a04d_utg_storyboard.png)

#### 阶段 4：窃密、短信拦截与设备管理器驻留

* **行为序列与强迫交互**：
  1. 受害者一旦开启名为 `Chrome` 的无障碍服务，恶意载荷即可读取所有前景窗口文字与控件节点并接管交互操作。
  2. 同时利用 Manifest 声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 拦截短信验证码，并凭借 `BIND_DEVICE_ADMIN` 与 `WRITE_SETTINGS` 实现防卸载及持久化控制。
* **真实诱骗原话 / 界面文案**：后台窃密与抗卸载阶段无新增前端文案披露。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与资产结构（确定性字节核验）**：
  * 未加壳标准 APK（1,489,290 字节），含 1 个未加壳主 DEX（2,164,004 字节，商用加壳特征命中为空），并内嵌 15 份 HTML/JS 资产用于高仿 WebView 引导页渲染。
* **AndroidManifest.xml 关键权限与组件配置**：
  * 清单共声明 35 项权限，明文命中：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。
  * DEX 代码明文命中：`AccessibilityService`、`AccessibilityNodeInfo`。
* **类名混淆与透明跳板对抗特征**：
  * 应用名称与无障碍服务名称均绑定 `@string/a="Chrome"`，与随机包名 `com.riverfront8` 形成品牌错配。
  * 自有核心业务类名全部混淆为短名（如 `p030b`、`p081r`、`p098b`），且此类名不在外层静态 DEX 中直接暴露，需在运行期解密加载。
  * 启动入口 Activity 配置透明跳转 `Theme` 隐藏过渡痕迹。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地实测在野样本逆向与真机 UTG 取证档案，无外部网页报告链接。
* **真实下载样本**：
  * SHA-256：`846a04a5a04dad7129abe56d82b0578d4e2af6d6f73cfdf9de364c001d00c24d`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_846a04a5a04dad71.apk`
