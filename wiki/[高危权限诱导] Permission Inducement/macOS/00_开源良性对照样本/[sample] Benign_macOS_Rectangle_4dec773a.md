# [sample] 良性对照：macOS 窗口管理工具 Rectangle 合规交互与按需辅助功能引导实证（4dec773a）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 窗口管理工具按需透明请求辅助功能权限，用于端侧反诱骗检测低误报基线校准）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `rxhanson/Rectangle`，本地归档版本 `Rectangle2.0.5.dmg`） · 跨地区通用开源桌面工具，无恶意发案与受害感染指标
* **涉事软件与样本**：开源应用 `Rectangle`（品类 `window_manager`） · 开源仓库 `https://github.com/rxhanson/Rectangle` · 安装包 `Rectangle2.0.5.dmg`（`4,940,143` B） · 涉及系统深链 `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility` · SHA-256 `4dec773a2f550d64147d88e07d987ce8119bdff045f1c6993a9a5eeb9f68496c` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-window_manager_4dec773a2f550d64.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动直入真实可用功能主界面（身份透明、零恐吓阻断）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱骗）。用户从开源发行渠道获取并安装 `Rectangle2.0.5.dmg` 后冷启动应用，直接进入 `Rectangle` 真实可用的原生偏好设置主界面（包含 `Shortcuts`、`Snap Areas`、`Behavior`、`App Settings` 标签页及各窗口分屏快捷键录制项）。
  2. 窗口归属包名与界面展示的品牌名称完全一致，绝不隐藏 Dock 进程冒充 `System Preferences` 或 `SecurityAgent`，亦不弹出虚假系统崩溃、错误码或缺失运行库恐吓提示来阻断正常功能访问。
* **真实诱骗原话 / 界面文案**：

> **【冷启动官方真实功能界面可见文案（英语，原生偏好设置窗口）】**
> * `"Shortcuts / Snap Areas / Behavior / App Settings"`（直译：“快捷键 / 贴靠区域 / 行为 / 应用设置”）
> * `"Left / Right / Center / Top / Bottom / Top Left / Top Right / Bottom Left / Bottom Right / Maximize / Almost Maximize / Maximize Height / Larger / Smaller / Move to Center / Restore / Next Display / Previous Display / Record Shortcut"`（直译：“左半屏 / 右半屏 / 居中 / 上半屏 / 下半屏 / 左上 / 右上 / 左下 / 右下 / 最大化 / 接近最大化 / 最大化高度 / 放大 / 缩小 / 移至中心 / 还原 / 下一显示器 / 上一显示器 / 录制快捷键”）

![阶段 1 实景（官方真实功能界面）：Rectangle 原生 Shortcuts 偏好设置窗口，顶部含 Shortcuts、Snap Areas、Behavior、App Settings 标签页，下方直接列示窗口分屏快捷键及 Record Shortcut 按钮，无虚假报错阻断](../../../assets/samples/macos/oss_official_rxhanson__Rectangle.png)

#### 阶段 2：用户主动触发窗口管理功能与原生透明权限说明

* **行为序列与强迫交互**：
  1. 仅当用户需要使用需要跨应用调整窗口几何位置的窗口管理功能时，应用才按需展示原生透明说明面板，明确解释辅助功能（Accessibility）权限与窗口移动/缩放功能之间的对应关系。
  2. 权限说明面板内保留取消、关闭或稍后配置的降级退路，不会通过全屏模态锁死或倒计时催促强迫用户立即授权。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段独立弹窗逐字原话（仅核验应用内采用原生透明说明面板解释权限与窗口管理功能对应关系，品牌身份与真实宿主包名一致，无恶意诱导话术）。

#### 阶段 3：按需跳转 macOS 系统辅助功能设置（无强锁循环）

* **行为序列与强迫交互**：
  1. 用户确认授权意向后，应用通过标准系统设置深链 `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility` 引导用户打开 macOS「隐私与安全性 → 辅助功能」列表，由用户在系统原生界面中手动勾选 `Rectangle`。
  2. 若用户在系统授权环节拒绝或暂不勾选并返回应用，应用不会通过定时轮询强制重复拉起系统设置页制造死循环，亦不劫持鼠标或键盘执行跨窗口合成点击。

![阶段 3 实景（macOS 系统设置参照图）：macOS「隐私与安全性」TCC 权限面板标准样式示例（图中以「输入监听 Input Monitoring」面板中的 Karabiner-Core-Service 开关为例；Rectangle 按需引导至对应「辅助功能 Privacy_Accessibility」原生设置页，绝不伪造系统框）](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

* **真实诱骗原话 / 界面文案**：原文未记录本阶段独立对话原话（系统设置页面均为 macOS 原生系统文本，不含恶意仿冒文案）。

#### 阶段 4：常规业务运行（零持久化防撤权与零静默窃密）

* **行为序列与强迫交互**：
  1. 在正常获得辅助功能权限后，应用仅执行用户配置的快捷键窗口分屏与显示区域调整操作。
  2. 应用不包含跨窗口合成点击防撤权逻辑，亦无后台隐藏驻留、TCC 篡改、剪贴板监听或钥匙串凭据窃取行为。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段具体交互话术（本样本为良性对照，无窃密或防撤权行为）。

---

### 真实样本静态逆向与代码对抗特征

* **安装包与归档基础特征**：本地归档安装包 `Rectangle2.0.5.dmg`（`4,940,143` B，SHA-256 `4dec773a2f550d64147d88e07d987ce8119bdff045f1c6993a9a5eeb9f68496c`），对应开源仓库 `rxhanson/Rectangle`，无加密载荷释放器或混淆壳层。
* **系统权限引导深链**：仅使用 macOS 标准系统设置 URL Scheme `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`，无隐藏后台脚本（`osascript` / `curl`）或伪造系统密码认证框（`SecurityAgent`）调用。
* **与恶意权限诱骗样本的关键区分特征**：① 窗口进程所属包名与对外展示品牌 `Rectangle` 完全一致；② 冷启动直入完整偏好设置界面，无故障错误码恐吓；③ 权限说明保留取消与退路，不存在阻塞式死循环重弹或跨进程自点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [rxhanson/Rectangle 官方 GitHub 仓库](https://github.com/rxhanson/Rectangle)
* **真实下载样本**：
  * SHA-256：`4dec773a2f550d64147d88e07d987ce8119bdff045f1c6993a9a5eeb9f68496c`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-window_manager_4dec773a2f550d64.dmg`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\rxhanson__Rectangle\Rectangle2.0.5.dmg`
