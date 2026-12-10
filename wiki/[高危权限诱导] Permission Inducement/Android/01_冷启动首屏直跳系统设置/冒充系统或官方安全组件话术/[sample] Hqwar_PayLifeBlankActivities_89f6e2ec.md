# [sample] Hqwar（`com.pagkijxim.tycdlm` / `89f6e2ec`）冒充 PayLife 银行卡安全与空标签隐蔽跳板及字节数组反射案

* **攻击类型**：高危权限诱导 · Android 银行卡安全品牌仿冒、空标签 `excludeFromRecents` 隐蔽跳板 Activity 阵列与字节数组反射装载
* **活跃时间与地区**：2019 年 · 面向欧洲金融支付用户（伪装银行卡安全应用 `PayLife Kartensicherheit`）· 单包在野实测样本（来源 `MalRadar_2014_2021`，未披露具体感染规模与涉案金额）
* **涉事软件与样本**：伪装桌面应用 `PayLife Kartensicherheit`（品牌 `PayLife`）；包名 `com.pagkijxim.tycdlm`；恶意家族 `Hqwar`；无障碍服务名 `PayLife`；Manifest 声明 22 项权限，高敏权限包括 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；SHA-256 `89f6e2ecfbd60f4edbdcb457313efd824379a9ea316a078995ac1eaf35fef270`（APK 大小 `466,620` 字节，归档于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_89f6e2ecfbd60f4e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `PayLife` 银行卡安全安装与隐身跳板阵列部署

* **行为序列与强迫交互**：
  1. 样本以 `PayLife Kartensicherheit` 伪装为合法银行卡安全保护工具完成安装，引导链中声明的十余个 Activity 均刻意配置 `android:label=""`，并共用图标 `@drawable/gnovtvwmsveg`。
  2. 多数跳板 Activity 叠加 `excludeFromRecents` 与 `singleTask` 启动模式，使应用窗口在最近任务列表中隐身以干扰任务栈追踪；`Application` 启动时通过字节数组解密并反射动态装载二阶段核心载荷。
* **真实诱骗原话 / 界面文案**：

> **【应用与无障碍服务伪装名称】**
> * `"PayLife Kartensicherheit"` / `"PayLife"`（PayLife 银行卡安全）

#### 阶段 2：冷启动直入系统无障碍列表与隐藏能力说明

* **行为序列与强迫交互**：
  1. 应用运行后不提供常规应用内安全说明，直接进入系统无障碍设置列表，在 `DOWNLOADED APPS` 栏位显示 `PayLife`（`Off` 状态）及深蓝底「my PayLife」品牌图标。
  2. 由于 Manifest 中该无障碍服务未声明 `android:description`，用户点击进入详情页后仅见 `"No description provided."`。
* **真实诱骗原话 / 界面文案**：

> **【服务详情页系统呈现文案】**
> * `"Use PayLife"`（使用 PayLife）
> * `"No description provided."`（未提供任何说明）

![阶段 2 实景（本机实拍）：系统无障碍设置列表「DOWNLOADED APPS」中冒充 my PayLife 图标的 PayLife 服务条目](../../../../assets/samples/android/89f6e2ecfbd6_raw_frame.png)

#### 阶段 3：诱导授予完全控制权限及拒权后转向后台常驻弹窗

* **行为序列与强迫交互**：
  1. 用户拨动 `Use PayLife` 开关后，系统弹出完全控制设备授权警告弹窗（列明屏幕读取、覆盖内容及代操作风险），含 `Allow` 与 `Deny` 选项。
  2. 真机 UTG 实测点击 `Deny` 拒绝授权后，+2.0s 与 +10.5s 探针捕捉到应用随即将授权界面切换为后台运行/电池优化豁免弹窗，询问是否允许 `PayLife Kartensicherheit` 始终在后台运行，并在屏幕中下区域叠加 `"Enable access for 'PayLife'"` Toast 提示，未发生崩溃。
* **真实诱骗原话 / 界面文案**：

> **【系统高危权限弹窗与拒权后转跳弹窗文案】**
> * `"Allow PayLife to have full control of your device?"`（允许 PayLife 完全控制您的设备吗？）
> * `"Let app always run in background? Allowing PayLife Kartensicherheit to always run in the background may reduce battery life."`（是否允许应用始终在后台运行？允许 PayLife Kartensicherheit 始终在后台运行可能会缩短电池续航。）
> * `"Enable access for 'PayLife'"`（请为“PayLife”启用权限）

![阶段 3 实景（本机实拍）：7 步真机动态运行序列，记录 PayLife 无障碍列表、空白详情页、完全控制警告弹窗及点选 Deny 后转跳后台常驻弹窗与 Toast 提示](../../../../assets/samples/android/89f6e2ecfbd6_utg_storyboard.png)

#### 阶段 4：二阶段银行木马载荷激活与多维窃密

* **行为序列与强迫交互**：
  1. 反射装载的二阶段载荷激活后，配合 `PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW` 与无障碍屏幕内容读取能力，监测银行与支付应用前景切换并实施覆盖层投递。
  2. 结合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 与 `READ_CONTACTS` 权限完成短信双因素验证码拦截与用户信息外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳主 DEX 与静态缺失特征**：本地确定性取证确认 APK（`466,620` 字节）含 1 个未加壳主 DEX（`357,308` 字节），Manifest 明文声明 22 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
* **代码与组件对抗手法**：
  * **字节数组反射装载**：无障碍服务具体实现类与跳转逻辑不在明文 DEX 静态可见路径中，由 `Application` 启动时通过字节数组解密并经反射动态加载二阶段载荷。
  * **隐身跳板与乱码混淆**：十余个引导 Activity 全设 `android:label=""` 并附加 `excludeFromRecents` / `singleTask`；类名与字段采用随机乱码命名（如 `SCoGtet`、`IZTjtACHVQ`）；无障碍配置未提供 `android:description`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为基于本地实测样本静态逆向与真机运行取证的单包独立档案；关联母事件：[Hqwar 加壳投放器伪装 Google Play Protect 与运营商服务更新诱开无障碍投放银行木马案](../../08_%E5%A4%9A%E9%98%B6%E6%AE%B5%E5%AD%90%E5%8C%85%E9%87%8A%E6%94%BE%E6%88%96%E5%90%8E%E5%8F%B0%E6%94%B9%E5%90%8D%E8%BF%9B%E7%A8%8B%E7%B4%A2%E6%9D%83/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Hqwar%E5%8A%A0%E5%A3%B3%E6%8A%95%E6%94%BE%E5%99%A8%E4%BC%AA%E8%A3%85Google%20Play%20Protect%E4%B8%8E%E8%BF%90%E8%90%A5%E5%95%86%E6%9C%8D%E5%8A%A1%E6%9B%B4%E6%96%B0%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%8A%95%E6%94%BE%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E6%A1%88.md)）。
* **真实下载样本**：
  * SHA-256：`89f6e2ecfbd60f4edbdcb457313efd824379a9ea316a078995ac1eaf35fef270`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_89f6e2ecfbd60f4e.apk`（另归档于 [Hqwar__89f6e2ecfb.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__89f6e2ecfb.apk) 及真机 UTG 目录 [Hqwar__89f6e2ecfb](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hqwar__89f6e2ecfb)）
