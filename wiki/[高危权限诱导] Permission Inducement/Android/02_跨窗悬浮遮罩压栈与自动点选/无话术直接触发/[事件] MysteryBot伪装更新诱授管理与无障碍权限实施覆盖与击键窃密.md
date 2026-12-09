# [事件] MysteryBot伪装更新诱授管理与无障碍权限实施覆盖与击键窃密

* **攻击类型**：伪装插件更新与高危权限诱导（覆盖攻击 + 触控击键窃密 + 文件加密勒索）
* **活跃时间与地区**：2018年6月1日披露（当时处于开发测试阶段，尚未大规模扩散） · 面向欧洲、澳洲、美洲及亚洲多国网银与社交用户 · 攻击目标清单覆盖全球约 100 款金融、支付与通讯应用
* **涉事软件与样本**：
  * **恶意家族**：`MysteryBot`（与 `LokiBot` 安卓银行木马共用同一 C2 服务器 `89.42.211.24`，疑为同一攻击者开发或升级迭代）
  * **伪装应用与包名**：`Adobe Flash Player`（包名 `install.apps`）
  * **样本 SHA-256**：`334f1efd0b347d54a418d1724d51f8451b7d0bebbd05f648383d05c00726a7ae`（关联同 C2 `LokiBot` 样本包名 `dddddddd.ssssss.hhhhhh.gggggggggg`，SHA-256：`0963bc9fbb6747e9475c94bb0387b7f4e444ff557dcd0fc81822dce7fab4c3e9`）
  * **C2 与勒索面板**：`89.42.211.24`（管理端含 `Myster_L0cker` 勒索仪表盘，勒索联系邮箱 `googleprotect[at]mail.ru`）
  * **高危权限**：`PACKAGE_USAGE_STATS`（使用情况访问权限）、`AccessibilityService`（无障碍服务）、设备管理器（Device Administrator）、悬浮窗与外部存储读写

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 Adobe Flash Player 安装包诱骗落地

* **行为序列与强迫交互**：
  1. 攻击者将 `MysteryBot` 恶意 APK 伪装为 `Adobe Flash Player`（包名 `install.apps`）诱导受害者下载安装。
  2. 该样本与 `LokiBot` 共享 C2 服务器 `89.42.211.24`，安装后作为常驻木马运行。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用名称】**
> * `"Adobe Flash Player"`（包名 `install.apps`）

![阶段 1 实景（报告原图）：Koodous 上 MysteryBot（install.apps）与 LokiBot 关联同一 C2 地址 89.42.211.24](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-2107278e06_419787bb.png)

#### 阶段 2：诱导开启使用情况访问、设备管理与无障碍特权

* **行为序列与强迫交互**：
  1. 由于 Android 7 及 Android 8 引入了更严格的 SELinux 与沙盒隔离机制导致旧版前台探测失效，恶意应用直接请求受害者开启系统“使用情况访问权限”（`PACKAGE_USAGE_STATS`），在系统列表中伪装为 `Adobe Flash Player` 诱导用户将开关拨至 `"On"`。
  2. 样本同时整合 `AccessibilityService`（无障碍服务）与设备管理器（Device Administrator）请求，利用用户对大量合法应用频繁索权形成的习惯性麻痹，促使受害者未经审慎核查即授予核心特权（并支持借助无障碍静默启用其他所需权限）。
* **真实诱骗原话 / 界面文案**：

> **【系统设置列表伪装项】**
> * `"Adobe Flash Player"` — 状态开关 `"On"`（诱导受害者在 Usage Access 授权列表手动开启）

#### 阶段 3：Android 7/8 精准覆盖层投放与零像素触控击键窃密

* **行为序列与强迫交互**：
  1. 获取 `PACKAGE_USAGE_STATS` 后，木马通过 `get_inj_list` 从 C2 拉取目标应用清单（涵盖 NAB、Chase、Bank of America、PayPal 等百余款银行及通讯软件），周期性轮询识别当前处于前台的包名。
  2. 当目标网银进入前台时，木马在准确时机弹出高仿钓鱼覆盖层，诱导受害者输入网银账号密码或信用卡信息。
  3. 与此同时，木马内置一套不依赖传统无障碍监听的触控键盘记录模块：依据屏幕方向与软键盘按键几何分布推算各行按键位置，在对应坐标上铺设带有 `FLAG_SECURE` 标记的不可见视图以捕获击键（样本分析时该模块尚未完成日志回传功能）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当目标应用处于前台时，恶意覆盖层以伪造登录页或银行验证页面形式索取账户凭据及信用卡信息。

#### 阶段 4：全功能远控窃密与“Myster_L0cker”文件勒索胁迫

* **行为序列与强迫交互**：
  1. 恶意客户端通过面板接收 C2 指令，执行短信窃取/拦截/群发/删除、默认短信管理器替换、来电转移、USSD 拨号及通讯录窃取等操作。
  2. 触发 `Screenlock` 勒索指令后，木马清空设备全部联系人，并将外部存储及子目录下所有文件逐一打包为带密码的独立 AES 加密 ZIP 压缩包后删除源文件，随后弹出胁迫窗口要求受害者联系攻击者邮箱获取解密密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 加密完成后向受害者弹出警告框，诬称其曾观看色情内容，并指示受害者发送邮件至 `googleprotect[at]mail.ru` 以获取文件解密密码。

![阶段 4 实景（报告原图）：MysteryBot C2 控制面板中的指令下发菜单（包含 Keylogg、Smsmnd、Screenlock 等）](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-2107278e06_40c56c47.png)

---

### 真实样本静态逆向与代码对抗特征

* **Android 7/8 前台探测与权限绕过机制**：针对高版本 Android 对后台进程枚举的沙盒限制，样本通过调用 `UsageStatsManager` 接口轮询最近使用的应用包名以精确对齐覆盖层弹出时机，并设计了借助 `AccessibilityService` 辅助自动赋权的逻辑架构。
* **零像素防截屏触控监听架构**：与传统依赖无障碍事件读取文本的木马不同，该模块通过屏幕分辨率与键值排布推算软键盘各行按键的物理区间，利用 `WindowManager` 注入带 `FLAG_SECURE` 属性（可屏蔽系统截屏可见性）且视区尺寸极小化/零像素化的透明监听层，依据 `ACTION_OUTSIDE` 触控事件与 Shift/Alt 状态切换还原输入内容。
* **勒索模块设计缺陷**：`Myster_L0cker` 在运行时仅生成 8 位字母数字密码，且为受害者分配 0–9999 范围内的随机 ID 而未做 C2 去重校验，存在密码暴力破解可行性及新旧受害者 ID 碰撞覆盖导致无法解密的架构缺陷。
* **端侧防御建议**：限制非官方商店侧载应用的 `PACKAGE_USAGE_STATS`、无障碍与设备管理器权限；在金融敏感页面输入阶段拦截第三方应用通过 `WindowManager` 在输入法区域上方叠加带 `FLAG_SECURE` 的异常透明触控视图。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MysteryBot; a new Android banking Trojan ready for Android 7 and 8 - ThreatFabric](https://www.threatfabric.com/blogs/mysterybot__a_new_android_banking_trojan_ready_for_android_7_and_8)
* [MysteryBot Android Trojan Abuses PACKAGE_USAGE_STATS and Zero-Pixel Views](https://www.scworld.com/news/mysterybot-android-trojan-aims-at-banking-apps)
