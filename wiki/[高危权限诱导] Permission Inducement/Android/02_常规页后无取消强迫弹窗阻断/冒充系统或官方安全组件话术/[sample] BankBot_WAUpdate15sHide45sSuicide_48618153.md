# [sample] BankBot 仿冒 WhatsApp 更新诱开无障碍并定时藏标自毁样本剖析（48618153）

* **攻击类型**：高危权限诱导（Android 无障碍服务滥用 + 仿冒应用更新弹窗诱导 + 定时隐藏桌面图标与反沙箱自毁）
* **活跃时间与地区**：2025 年 · 葡语区（巴西/葡萄牙等葡语用户群体，界面弹窗及引导文案均为葡萄牙语）
* **涉事软件与样本**：
  * **恶意家族**：`BankBot`（归属母事件：`[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据`）
  * **伪装品牌与应用**：WhatsApp（WA）官方更新/升级包；桌面显示名 `Atualização WA [4ed5]`（注入随机十六进制变体标识 `[4ed5]`）
  * **应用包名与组件**：Manifest 包名 `com.gelini`（内部代码包名 `com.irifix`）；核心入口 `com.irifix.MainActivity`（含内部类 `com.irifix.MainActivity$a$1`）；无障碍服务 `com.irifix.AccService`（Manifest 未声明独立 `android:label`，系统无障碍列表中显示为空或继承应用名）
  * **高危权限与敏感 API**：AndroidManifest 共声明 5 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`REQUEST_INSTALL_PACKAGES`；DEX 明文命中 `AccessibilityService`、`AccessibilityNodeInfo`
  * **样本哈希与体积**：SHA-256 `48618153df1b2b5be3f83e6e1fa6aa5f517b173b10f3f6e925d1598a22b459e1`；APK 总计 `1,168,015` 字节（未加壳标准 APK，含 1 个明文 DEX 共 `952,960` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_48618153df1b2b5b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 WhatsApp 更新落地与定时隐藏桌面图标

* **行为序列与强迫交互**：
  1. 样本以 `Atualização WA [4ed5]`（WhatsApp 更新包）为名安装至受害者 Android 设备，外部包名 `com.gelini` 与内部代码包 `com.irifix` 构成套壳拼接，并在桌面显示名中注入随机十六进制标签 `[4ed5]` 用于区分批量分发变体。
  2. 应用安装启动后即开启后台计时器：**15 秒后调用 `setComponentEnabledSetting` 禁用 `MainActivity`**，使桌面图标自动消失以规避用户事后查找与卸载（真机动态测试第 2 至第 8 帧显示 `NexusLauncherActivity` 桌面上目标图标已隐藏，尝试按包名强制重拉亦无法进入可见业务界面）。
  3. 同时内置 **45 秒未获权自动退出/自毁机制**，若在 45 秒内未检测到自身无障碍服务启用，进程自动终止，以此规避自动化沙箱与动态遍历分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用安装前引流及桌面藏标时的附加文本话术。

#### 阶段 2：冷启动不可取消弹窗阻断与受限设置引导

* **行为序列与强迫交互**：
  1. 应用冷启动后，`MainActivity` 在子线程检测自身无障碍服务 `AccService` 是否已启用。
  2. 检测到未启用时，立即在主界面弹出不可取消的原生 `AlertDialog`，将无障碍权限伪装为“更新 WhatsApp（WA）”的必要步骤，阻断用户跳过或关闭弹窗。
  3. 弹窗内展示通过硬编码 `Html.fromHtml` 拼接生成的引导文案，指导用户前往系统 `Serviços`（无障碍服务列表）中启用对应服务，并附带受限设置（Restricted Settings）开启指导以绕过 Android 系统的侧载受限拦截。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（冷启动强制更新诱导弹窗）】**
> * 弹窗以「更新 WA（WhatsApp 更新）」为名义，通过硬编码 `Html.fromHtml` 拼接的不可取消对话框，引导用户前往系统「Serviços」中开启无障碍服务 `AccService`。

#### 阶段 3：跳转系统无障碍设置、空标签隐藏与跨窗催权模式

* **行为序列与强迫交互**：
  1. 用户点击引导弹窗确认后，应用直接调用跳转至系统无障碍设置页面（`ACTION_ACCESSIBILITY_SETTINGS`）。
  2. 由于样本在 Manifest 中刻意省略无障碍服务的 `android:label`，系统无障碍列表中对应条目显示为空白或继承应用名，削弱用户对未知后台服务来源的警觉。
  3. 在同类无障碍跨窗催权行为序列中，恶意应用通常在系统无障碍列表上方并发压栈弹出顶部通知卡片或引导提示框，持续催促用户授权并阻断返回。
* **真实诱骗原话 / 界面文案**：原文未披露本包系统设置页叠加浮层的逐字原话（同序列跨窗催权机制参照界面中的顶部通知显示 `"Update"` / `"Attention required"`）。

![阶段 3 实景（同序列跨窗催权机制参照，非本包界面）：系统无障碍列表页顶部并发叠加白色催权通知卡片（显示 Update / Attention required）并配合后台运行确认框的跨窗催权流转状态](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权后弹出“更新成功”完成心理闭环并转入后台窃密

* **行为序列与强迫交互**：
  1. 当用户开启 `AccService` 无障碍权限（或真机测试触发 `MainActivity` 完成态）后，应用立即弹出葡萄牙语提示框，宣称更新已成功应用且仅提供唯一按钮「继续（CONTINUAR）」。
  2. 用户点击「CONTINUAR」后，应用退入后台并维持桌面图标隐藏状态，使受害者误以为 WhatsApp 更新已完成，实际则在获得 `BIND_ACCESSIBILITY_SERVICE` 与 `REQUEST_INSTALL_PACKAGES` 权限后转入隐蔽驻留、银行凭据覆盖窃取或阶段二载荷投递阶段。
* **真实诱骗原话 / 界面文案**：

> **【真机实采弹窗文案（获权后伪装“更新成功”闭环弹窗）】**
> * 标题：`Atenção`（注意）
> * 正文：`"Atualização aplicada com sucesso."`（更新已成功应用。）
> * 唯一按钮：`"CONTINUAR"`（继续）

![阶段 4 实景（本机实拍 UTG 8 帧流转图）：首帧展示 MainActivity 弹出葡语 "Atenção / Atualização aplicada com sucesso." 及唯一按钮 "CONTINUAR"，第 2 至第 8 帧显示退回 NexusLauncherActivity 桌面且目标图标已隐藏、多次重拉均未恢复可见界面](../../../../assets/samples/android/48618153df1b_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构**：经本地 ZIP/AXML/DEX 静态取证核验，本样本为未加壳标准 APK（总计 `1,168,015` 字节），包含 1 个明文 DEX 文件（`952,960` 字节），无商用加壳特征。
* **套壳包名错配与变体标识**：Manifest 声明包名 `com.gelini` 与内部代码包 `com.irifix`（`com.irifix.MainActivity`、`com.irifix.MainActivity$a$1`、`com.irifix.AccService`）不一致；桌面名称 `Atualização WA [4ed5]` 注入随机十六进制标记 `[4ed5]` 用于批量生成区分。
* **无障碍配置与隐匿手法**：
  * `AccService` 未在 `AndroidManifest.xml` 中设置 `android:label`，在系统无障碍服务列表中呈现为空白或直接继承伪装应用名。
  * 全部界面引导文案采用硬编码 `Html.fromHtml` 动态拼接生成。
  * 利用 `setComponentEnabledSetting` 在启动后 15 秒禁用 `MainActivity` 组件实现图标自隐匿，并配合 45 秒未获权自动退出定时器规避动态分析。
* **权限与敏感 API**：`AndroidManifest.xml` 共声明 5 项权限，明文包含 `BIND_ACCESSIBILITY_SERVICE` 与 `REQUEST_INSTALL_PACKAGES`，DEX 代码命中 `AccessibilityService` 与 `AccessibilityNodeInfo`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页来源（本档案基于本地捕获在野 APK 样本的静态字节取证与真机 UTG 动态实测生成；关联母事件见 `[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据`）
* **真实下载样本**：
  * 完整 SHA-256：`48618153df1b2b5be3f83e6e1fa6aa5f517b173b10f3f6e925d1598a22b459e1`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_48618153df1b2b5b.apk`
  * 本地原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__48618153df.apk`
  * 本地真机 UTG 实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BankBot__48618153df`
