# [sample] Android Alien 银行木马仿冒系统更新 Android-UPDATE 诱导开启无障碍与默认短信及 USSD 呼叫转移实样

* **攻击类型**：高危权限诱导（仿冒系统紧急安全更新诱导侧载，通过无障碍服务连续抢占通知监听、默认短信角色与设备管理器，配合 USSD 呼叫转移与 WebView 注入实施网银窃密）
* **活跃时间与地区**：首次捕获/归档于 `2021-12-07` · 地区与具体感染/涉案金额指标在原始档案中未披露（源自 `live_malwarebazaar` 在野恶意样本归档，关联事件：`[事件] Alien安卓银行木马伪装邮政与疫情工具诱导无障碍联动开启通知监听窃取双因素动态码案`）
* **涉事软件与样本**：
  * **恶意家族与演进谱系**：`Alien`（`Cerberus` 银行木马演进分支）
  * **仿冒应用名称与包名**：桌面显示名仿冒系统更新 `Android-UPDATE`，随机 30 字符包名 `com.mhiauaqmlacl.ypmsfwbkjhsbeoz`，原始交付文件名 `vpc0uUb5QX.apk`（`targetSdk=29`，文件大小 `361,949` 字节）
  * **签名证书**：使用泄露的 AOSP 测试签名密钥（`android@android.com`）
  * **高危权限与组件**：AndroidManifest 声明 25 项权限，实测核心权限与组件同时覆盖无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、设备管理器（`BIND_DEVICE_ADMIN`）、短信读写与收发（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）及联系人读取（`READ_CONTACTS`）
  * **样本哈希与本地总库路径**：SHA-256 `92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4` · 本地归档位于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Alien_92961b73092e_92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Alien_92961b73092ec235.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪造系统安全更新身份降低戒备）

* **行为序列与强迫交互**：
  1. 攻击者将木马应用伪装成系统级维护组件，对外显示名称设置为 `Android-UPDATE`，借「Android 系统紧急安全更新」主题接触目标用户，利用系统补丁提示降低受害者对非官方应用来源的戒备心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以“Android 系统紧急安全更新”名义包装恶意应用 `Android-UPDATE` 并诱导目标用户下载安装。

#### 阶段 2：诱导侧载安装（落地精简权限伪系统包）

* **行为序列与强迫交互**：
  1. 受害者侧载并安装 `vpc0uUb5QX.apk`（包名 `com.mhiauaqmlacl.ypmsfwbkjhsbeoz`）。该样本采用较为紧凑的清单声明策略（AndroidManifest 声明 25 项权限，主结构仅包含 18 项核心交互与功能所需权限组合），表面权限规模相比传统大而全木马更克制。
  2. 样本使用 `targetSdk=29` 与泄露的 AOSP 测试私钥（`android@android.com`）签名封装，在系统桌面或应用列表中呈现为系统更新条目。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（无障碍引导与连环夺权）

* **行为序列与强迫交互**：
  1. 应用启动后，以系统风险告警、安全更新或权限修复等紧迫性界面话术作为前置诱导，采用单步显性借口阻断弹窗配合剥离取消/拒权路径的循环交互，将受害者引导至系统无障碍设置页面开启无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）。
  2. 一旦获得无障碍窗口读取与自动点击控制权（`a11y_find_by_id`、`a11y_global_action`、`a11y_window_content`），木马随即通过自动跳转与模拟代点连续夺取通知监听权限（`notif_listener_jump`）、抢占系统默认短信应用角色（`default_sms_change`）并激活设备管理器（`BIND_DEVICE_ADMIN` / `device_admin_lock`）。

![图 1：步骤 1（诱导话术 · 伪造系统安全扫描/设备告警前置诱导流转参照）：呼应 `Alien` 以系统风险告警或性能优化话术制造紧迫感并引导前往权限设置（画面实景：8步真机UTG流转：伪装DR.SECURITY杀毒扫描告警页显示RISKY/IN DANGER风险提示，诱导用户点击底部ENABLE NOW开启高危防护权限）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：原文未披露本样本实采端内具体对话文案（上图为同序列伪造系统安全告警诱导开启高危防护权限的真机流转参照）。

#### 阶段 4：窃密、通信截断与远控收割（USSD 转移、默认短信接管与 WebView 注入）

* **行为序列与强迫交互**：
  1. 夺取默认短信与通知监听后，木马拦截并窃取目标设备的短信验证码与推送双因素认证（2FA）动态码。
  2. 通过下发 USSD 呼叫转移指令（`call_forwarding_ussd`），木马隐蔽将受害者的银行核验来电转移，截断正常语音风控核验通道。
  3. 配合锁屏 PIN 检测与 WebView JavaScript 注入能力在目标金融应用上覆盖钓鱼页面，窃取网银登录凭据；同时可通过设备管理器实施远程锁屏（`device_admin_lock`）并阻止受害者撤销权限或卸载应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 满配攻击原语**：本地静态字节核验确认该 APK（`361,949` 字节）未采用商用加壳保护，内含 1 个明文可读的 `classes.dex`（`495,208` 字节）。在相对紧凑的清单权限规模下，DEX 内实测命中全套 `Alien` 核心原语，包括无障碍节点定位与全局操作（`AccessibilityService`、`AccessibilityNodeInfo`、`a11y_find_by_id`、`a11y_global_action`、`a11y_window_content`）、USSD 呼叫转移（`call_forwarding_ussd`）、默认短信切换（`default_sms_change`）、通知监听设置跳转（`notif_listener_jump`）、设备管理远程锁屏（`device_admin_lock`）、锁屏 PIN 检测、WebView JS 注入与动态 DEX 加载能力。
* **三高危组件同步激活与随机化封装**：Manifest 同时声明无障碍绑定（`BIND_ACCESSIBILITY_SERVICE`）、设备管理绑定（`BIND_DEVICE_ADMIN`）与短信/通讯录敏感权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`），并以随机生成的 30 字符包名 `com.mhiauaqmlacl.ypmsfwbkjhsbeoz` 搭配 `Android-UPDATE` 显示名和泄露的 AOSP 测试密钥 `android@android.com` 完成伪装打包。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附独立公开网页分析链接（关联主事件档案：`[事件] Alien安卓银行木马伪装邮政与疫情工具诱导无障碍联动开启通知监听窃取双因素动态码案`）
* **真实下载样本**：
  * [MalwareBazaar 样本归档 (`92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4`)](https://bazaar.abuse.ch/sample/92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4/)
  * 完整 SHA-256：`92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Alien_92961b73092e_92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Alien_92961b73092ec235.apk`
