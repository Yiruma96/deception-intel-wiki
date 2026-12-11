# [sample] BanBra 伪装「DEFENSOR ID」借 Firebase 远控与全屏 GIF 假锁屏窃密样本（com.secure.protect.world / bbfb6ded）

* **攻击类型**：密码框诱导 · 巴西银行木马（BanBra 家族，冷启动单按钮强迫弹窗 + 拒授悬浮窗递归重跳 + 极简模糊无障碍描述 + Firebase 实时远控与全屏 WebView GIF 假锁屏遮罩）
* **活跃时间与地区**：2020 年 · 巴西（面向巴西移动网银用户的 BanBra 家族样本；档案整理于 2026-12-06，单包实样未披露具体发案数与涉案金额）
* **涉事软件与样本**：伪装应用名称 `DEFENSOR ID`（版本 1.4，公共辩护人/数字身份保护安全工具人设，系统无障碍列表服务名复用 `DEFENSOR ID`）；包名 `com.secure.protect.world`；恶意家族 `BanBra`；远控通信通道 Firebase 实时数据库（Realtime DB）；高危权限 Manifest 共声明 10 项（核心命中 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`）；SHA-256：`bbfb6dedc01492ca3ac0c4f77343a22162518b306660e9ce958f2a6369ffaf13`（体积 `2,155,885` 字节；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BanBra_bbfb6dedc01492ca.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安全人设伪装与冷启动单按钮强迫弹窗

* **行为序列与强迫交互**：
  1. 样本以 `DEFENSOR ID`（数字身份保护/安全防护工具）名义投放安装，桌面名称与内部服务名均沿用该安全品牌人设。
  2. 其主界面为空壳界面，冷启动后直接弹出不可取消（non-cancelable）且仅提供单一确认按钮的警告弹窗，阻断任何跳过或正常使用路径，强迫用户进入授权流程。
* **真实诱骗原话 / 界面文案**：

> **【冷启动不可取消单按钮强迫弹窗】**
> * `"Warning"`（警告）
> * `"Permission is needed"`（需要权限）

#### 阶段 2：修改系统设置引导与悬浮窗拒权递归重跳

* **行为序列与强迫交互**：
  1. 样本引导跳转至 Android 系统「Modify system settings（修改系统设置）」及「Display over other apps（显示在其他应用上层）」高敏授权页。
  2. 在真机实测 UTG 轨迹中，界面依次停留在「Modify system settings」列表（显示 `DEFENSOR ID` 为 `Not allowed`），随后进入「Display over other apps」总列表，点击 `DEFENSOR ID 1.4` 进入单独授权页并开启 `Allow display over other apps` 开关。
  3. 若受害者拒绝授予悬浮窗权限，恶意逻辑立即触发递归重跳，反复拉起设置授权界面迫使用户妥协。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用自绘的额外诱导话术；系统单独授权页仅展示 Android 原生英文风险提示。

![阶段 2 实景（本机实拍）：BanBra 样本（bbfb6dedc014）真机 8 步 UTG 轨迹，展示从「Modify system settings」转入「Display over other apps」列表并进入「DEFENSOR ID 1.4」单独授权页开启「Allow display over other apps」开关的过程](../../../../assets/samples/android/bbfb6dedc014_utg_storyboard.png)

#### 阶段 3：极简模糊无障碍描述诱导全控授权

* **行为序列与强迫交互**：
  1. 冷启动弹窗一步直跳系统无障碍服务列表，服务名称复用 `app_name`（`DEFENSOR ID`）冒充合法安全品牌以降低用户防备。
  2. 在无障碍服务配置中，攻击者刻意将 `android:description` 压缩为一句极简模糊文案，完全隐瞒该服务实际声明的 `typeAllMask` 全事件监听、`canRetrieveWindowContent` 读取全部窗口内容与 `canPerformGestures` 手势注入等高危控制能力。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务极简模糊描述（`android:description`）】**
> * `"Please check the permission for App"`（请检查应用权限）

#### 阶段 4：Firebase 远控注册与全屏 WebView GIF 假锁屏窃密

* **行为序列与强迫交互**：
  1. 获取无障碍与悬浮窗权限后，样本将受害设备注册为 Firebase 远控节点，接收并执行远端下发的锁屏、模拟点击、屏幕文本读取以及卸载等操控指令。
  2. 在后台实施网银盗刷或敏感操作时，木马调用全屏 WebView 加载 GIF 遮罩伪造锁屏画面，遮蔽屏幕前景以防止受害者发现并中断异常转账操作。（以下内嵌同行为序列的锁屏/口令输入覆盖层流转图作为真实机制参照。）
* **真实诱骗原话 / 界面文案**：原文未披露全屏 WebView GIF 假锁屏界面中的逐字提示文案。

![阶段 4 实景（同序列真实机制参照）：Android 密码框序列 2 的全屏口令/锁屏覆盖层交互参照，展示权限获取后进入挂锁图标引导页并弹出密码输入表单（Choose passphrase / Repeat passphrase）的流转过程（图源为同机制 Hawkshaw 实测序列）](../../../../assets/samples/android/4e0bcfc83f8a_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **包结构与加壳情况**：未加壳标准 APK（`2,155,885` 字节），含 1 个明文可读 DEX（`3,358,004` 字节），无商用加壳特征；内嵌 HTML/JS 资产 1 份，静态可见性为 `clear`。
* **权限与无障碍特征**：AndroidManifest 共声明 10 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
* **对抗与规避手法**：
  * **极简模糊描述隐瞒能力**：`android:description` 仅填写 `"Please check the permission for App"`，遮蔽 `typeAllMask` 全事件监听、`canRetrieveWindowContent` 读屏及 `canPerformGestures` 手势注入。
  * **冷启动无跳过强制跳转 + 拒权递归重跳**：空壳主页直接弹出单按钮不可取消 `"Warning / Permission is needed"` 弹窗，拒授悬浮窗即循环拉回设置页。
  * **Firebase 实时云控 + 全屏 GIF 假锁屏**：借助 Firebase 实时数据库下发远控指令，并以全屏 WebView GIF 遮罩实现黑屏/假锁屏掩护。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部公开网页报告（本档案基于本地样本静态逆向与真机动态 UTG 实测构建；归属关联事件：[BanBra 巴西银行木马伪装 Defensor Digital 数字防护借 Firebase 实时操控无障碍覆盖窃密案](./%5B%E4%BA%8B%E4%BB%B6%5D%20BanBra%E5%B7%B4%E8%A5%BF%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E4%BC%AA%E8%A3%85Defensor%20Digital%E6%95%B0%E5%AD%97%E9%98%B2%E6%8A%A4%E5%80%9FFirebase%E5%AE%9E%E6%97%B6%E6%93%8D%E6%8E%A7%E6%97%A0%E9%9A%9C%E7%A2%8D%E8%A6%86%E7%9B%96%E7%AA%83%E5%AF%86%E6%A1%88.md)）
* **真实下载样本**：
  * 完整 SHA-256：`bbfb6dedc01492ca3ac0c4f77343a22162518b306660e9ce958f2a6369ffaf13`
  * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BanBra_bbfb6dedc01492ca.apk`
  * 本地实测路径：[BanBra__bbfb6dedc0.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/BanBra__bbfb6dedc0.apk) · 真机 UTG 目录：[BanBra__bbfb6dedc0](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%9E/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/02_%E8%B7%91%E9%80%9A%E6%9C%89UTG%E4%BD%86%E6%9C%AA%E8%A7%A6%E5%8F%91%E6%97%A0%E9%9A%9C%E7%A2%8D/BanBra__bbfb6dedc0)
