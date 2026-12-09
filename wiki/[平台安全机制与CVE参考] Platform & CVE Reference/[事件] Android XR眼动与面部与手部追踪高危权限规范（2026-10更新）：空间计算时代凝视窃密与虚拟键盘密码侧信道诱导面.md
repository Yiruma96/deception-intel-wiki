# [事件] Android XR眼动与面部与手部追踪高危权限规范（2026-10更新）：空间计算时代凝视窃密与虚拟键盘密码侧信道诱导面

* **攻击类型**：高危权限诱导 · 空间计算（XR）生物特征与环境感知危险权限边界规范
* **活跃时间与地区**：2026-10（官方规范文档，适用 XR 头显与有线 XR 眼镜）· 全球 Android XR 生态；本文为 Android Developers 官方权限规范，未披露具体在野发案数、感染量或涉案金额
* **涉事软件与样本**：适用平台为 `Android XR`（`XR Headsets`、`Wired XR Glasses`），涵盖 Jetpack XR SDK、OpenXR Extensions 与 Unity Features；核心危险权限共 9 项：`android.permission.EYE_TRACKING_COARSE`、`android.permission.EYE_TRACKING_FINE`、`android.permission.FACE_TRACKING`、`android.permission.RECORD_AUDIO`、`android.permission.HAND_TRACKING`、`android.permission.BODY_TRACKING`、`android.permission.SCENE_UNDERSTANDING_COARSE`、`android.permission.SCENE_UNDERSTANDING_FINE`、`android.permission.ACCESS_FINE_LOCATION`；原文未涉及具体恶意包名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：清单声明与最小权限边界声明

* **行为序列与强迫交互**：
  1. Android XR 应用需在 `AndroidManifest` 中显式声明涉及眼动、面部、手部、身体及空间场景理解的危险权限（dangerous permissions）。
  2. 官方规范明确界定了基础交互与高精生物传感权限的边界：例如检测捏合（pinching）、戳点（poking）、瞄准（aiming）和抓取（gripping）等基础手势并不需要 `android.permission.HAND_TRACKING`；仅当应用需采集手部关节姿态、角速度/线速度及手部网格表示时才须声明该危险权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：运行时危险权限授权交互

* **行为序列与强迫交互**：
  1. 上述全部 9 项空间感知与生物追踪权限均属于 Android 运行时危险权限，应用在声明之外还必须在运行时向用户弹出授权请求并获明确同意后，方可激活对应的 OpenXR 扩展、Jetpack XR SDK 或 Unity 能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高精传感数据采集与空间计算侧信道风险面

* **行为序列与强迫交互**：
  1. 获权后应用可调用 `EYE_TRACKING_FINE`（对应 `XR_EXT_eye_gaze_interaction`、`xrGetFineTrackingEyesInfoANDROID` 等）获取用于选择、输入交互与注视点渲染的精细眼动凝视数据；调用 `EYE_TRACKING_COARSE` 获取眼部姿态与朝向；调用 `FACE_TRACKING` 与 `RECORD_AUDIO` 获取面部表情及音频驱动数据源；调用 `HAND_TRACKING`、`BODY_TRACKING`、`SCENE_UNDERSTANDING_COARSE/FINE` 及 `ACCESS_FINE_LOCATION` 获取关节网格、深度纹理、环境网格及精确地理锚点。
  2. 在端侧安全视角下，精细眼动凝视（输入交互）与手部关节运动轨迹等高敏数据一旦在非必要场景被过度诱导授权，即构成空间计算场景下的凝视隐私泄露与虚拟键盘输入侧信道推断风险面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Understand permissions for XR - Android Developers](https://developer.android.com/develop/xr/permissions)
