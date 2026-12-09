# [sample] GoldDigger 仿冒印尼税务应用 `M-Pajak` 滥用不可见字符别名与加壳窃密案（`edbf6a19`）

* **攻击类型**：其他用户行为诱骗 · 政务税务应用仿冒与高权限木马（`GoldDigger` / `GoldFactory` 家族）
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 捕获） · 面向印度尼西亚税务用户（桌面仿冒印尼税务移动门户 `M-Pajak`，资源字符串内含简体/繁体中文权限与密码引导文案） · 单包体积 `18,425,045` 字节（共 `1,098` 个条目，未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger` / `GoldFactory`
  * **伪装应用与包名**：桌面显示名 `M-Pajak`，包名 `com.brjq.zukk.rtf.jacvsu`（`minSdk=26` / `targetSdk=32`）
  * **签名证书**：`META-INF/8E5ADE6F.RSA`（主体字段含 `CN=Th` 与 `8e5ade6f15d1446989ac37bd05e96e2d`）
  * **加固壳与原生库**：`libdpt` 壳（`assets/OoooooOooo` 约 `2.51 MB`、`assets/vwwwwwvwww/*/libdpt.so`），携带 `libgod.so`、`libwechatbacktrace.so`、`libtrace-canary.so` 及多组随机命名原生库（`libQuProFvm.so`、`libASDFGHJ.so`、`libgQOQVKER.so`、`libVBkAKrwm.so` 等）
  * **关键组件与高危权限**：Manifest 检出 `48` 项 `android.permission.*` 引用（含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`READ_SMS` 等），声明无障碍服务 `c0514d02...service.FocusService`、多别名组件（`AliasActivity`、`AliasGoogleActivity`、`AliasTmpActivity`）与 `U+2064` 不可见字符标签，以及 `asd.fgh.*`、`asd.kkalive.com.daemon.*` 守护组件
  * **完整 SHA-256**：`edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger_edbf6a195a1a_edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger_edbf6a195a1acb4b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印尼税务应用 `M-Pajak` 投放与不可见别名隐身

* **行为序列与强迫交互**：
  1. 样本以印尼税务官方应用 `M-Pajak` 伪装桌面身份，底层采用随机四段式包名 `com.brjq.zukk.rtf.jacvsu` 规避品牌包名校验。
  2. Manifest 与资源表结合 `AliasTmpActivity`、`AliasGoogleActivity` 等多别名组件及 `U+2064` 不可见字符，用于桌面图标切换与入口隐蔽，并在 `META-INF/` 目录下混入大量伪装 XML/PNG 资源条目干扰静态扫描。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名称（`resources.arsc`）】**
> * `"M-Pajak"`

#### 阶段 2：以税务核验与首次激活名义诱导信息录入准备

* **行为序列与强迫交互**：
  1. 启动后应用依赖 `libdpt.so` 解密加载 `assets/OoooooOooo` 业务 DEX，围绕首次激活与身份核验流程展开交互。
  2. 实测 `resources.arsc` 明文串包含中文首次激活提示、身份证号输入、登录密码设置及字符组合校验规则提示（与同源样本泄露的中文模板一致）。
* **真实诱骗原话 / 界面文案**：

> **【激活与身份/密码设置引导文案（`resources.arsc` 实测明文串）】**
> * `请激活软件进行首次验证。`
> * `请输入您的身份证号码。`
> * `请设置登录密码。`
> * `请输入6–12位，最少1个字母+数字组合`

#### 阶段 3：诱导开启无障碍服务与多项系统敏感权限

* **行为序列与强迫交互**：
  1. Manifest 声明无障碍服务 `c0514d029f3534c69a16d16654cb7c3b1...service.FocusService`，并同步申请悬浮窗（`SYSTEM_ALERT_WINDOW`）、设备管理器（`BIND_DEVICE_ADMIN`）及短信读取（`READ_SMS`）等高危权限。
  2. `resources.arsc` 包含无障碍开启提示、屏幕录制授权请求以及拒权后的功能受限施压与设置跳转提示。
* **真实诱骗原话 / 界面文案**：

> **【无障碍及系统权限引导文案（`resources.arsc` 实测明文串）】**
> * `请单击以启用辅助功能。`
> * `请求屏幕录制权限`
> * `如果没有开启权限 会影响部分功能的正常使用。`
> * `取得权限失败，无法执行操作。`
> * `检查权限 请不要触摸手机屏幕。`

#### 阶段 4：后台保活驻留与高危窃密边界

* **行为序列与强迫交互**：
  1. 样本注册 `asd.kkalive.com.daemon.*`（含 `OnePxActivity`、`DaemonService`、`BootSSSReceiver`、`DeviceReceiver`）及 `asd.fgh.account.*` 账号同步组件，用于在获权后维持进程常驻并防止卸载。
  2. **静态分析边界**：由于单 `classes.dex` 受 `libdpt` 加壳保护且包内未见明文 HTML 覆盖层资产，实际网银覆盖画面与远端数据回传通道需通过运行期脱壳观测确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多态哈希组件与同源指纹**：无障碍服务类采用 3 段 33 位十六进制随机包名路径，签名主体复用团伙模板（`CN=Th` + 32 位哈希），`resources.arsc` 中存在 `[.Iny]` 结尾的自定义加密字符串尾标。
* **多层次对抗与保活组件**：结合 `libdpt.so` DEX 加固、`libgod.so` 原生库与 `libwechatbacktrace.so` 等第三方/随机命名 SO 库；`META-INF/` 下存在伪装成系统 XML/WebP/PNG 的冗余干扰文件；内置 `U+2064` 不可见字符标签与 `asd.kkalive.com.daemon.*` 后台保活集群。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇基于本地捕获实样静态校验及历史分析档案整理）
* **真实下载样本**：
  * **完整 SHA-256**：`edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger_edbf6a195a1a_edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger_edbf6a195a1acb4b.apk`
  * **关联历史归档路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\edbf6a195a1acb4b\edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.zip`（归档密码 `infected`）
