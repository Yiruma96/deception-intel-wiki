# [sample] Cerberus 2020（scissors.boss.wide / 4ff95cad）尾随空格伪装系统更新、反射注入加密 ThE.json 与拒权循环重拉无障碍案

* **攻击类型**：高危权限诱导 · Android 银行木马伪装 OTA 系统更新、加密 JSON 二阶段反射注入与拒权死循环重拉无障碍设置
* **活跃时间与地区**：2020 年（源自 `MalRadar_2014_2021` 样本池） · 面向英语与意大利语受众（英文桌面名 + 意大利语无障碍服务名双语错配伪装） · 真机 UTG 实测复现 6 帧，拒权后确认存在重新拉起无障碍设置行为
* **涉事软件与样本**：伪装桌面显示名 `"Android System Update "`（末尾含尾随空格）｜包名 `scissors.boss.wide`｜恶意家族 `Cerberus`｜伪装无障碍服务名 `"Aggiornamento del sistema"`｜加密二阶段载荷 `assets/ThE.json`｜高危权限（共 22 项 Manifest 权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）｜SHA-256 `4ff95cadf83b47d1305f1deb4315e6387c4c0d58a0bdd12f74e866938c48baa5`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_4ff95cadf83b47d1.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：尾随空格身份伪装与加密 JSON 二阶段载荷动态注入

* **行为序列与强迫交互**：
  1. 样本以 `"Android System Update "`（末尾故意附加一个尾随空格）为桌面应用显示名称，冒充系统级 Android OTA 更新组件，借尾部空白字符对抗精确字符串匹配并干扰列表对齐识别。
  2. 应用将真正用于权限引导的页面逻辑与恶意业务代码藏匿在伪装为普通配置文件的加密载荷 `assets/ThE.json` 中，在外层 Manifest 仅暴露无障碍服务外壳；冷启动后由运行期反射调用 `DexClassLoader` 解密并动态装载 `assets/ThE.json` 执行。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用入口身份伪装文案】**
> * `"Android System Update "`（Android 系统更新，名称末尾带有隐藏尾随空格）

#### 阶段 2：冷启动直入系统无障碍列表与双语错配伪装

* **行为序列与强迫交互**：
  1. 在真机 UTG 实测中，应用冷启动后直接跳过常规透明说明页或仅通过极短中转将用户强行导向 Android 系统“Accessibility（无障碍）”设置列表页，未见可取消或可跳过的良性降级引导界面。
  2. 系统无障碍列表 `DOWNLOADED APPS` 栏下展示绿色 Android 机器人图标及意大利语名称 `"Aggiornamento del sistema"`（系统更新，当前状态 `Off`），与英文桌面名构成“英/意双语错配”伪装。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表伪装名称】**
> * `"Aggiornamento del sistema"`（意大利语：系统更新）

![阶段 2 实景（本机实拍）：系统深色 Accessibility 设置列表页，DOWNLOADED APPS 栏下展示伪装为 Android 机器人图标的意大利语服务项 Aggiornamento del sistema (Off)](../../../../assets/samples/android/4ff95cadf83b_raw_frame.png)

#### 阶段 3：空白说明诱导进入服务详情与高危全控确认

* **行为序列与强迫交互**：
  1. 点击系统列表中的 `"Aggiornamento del sistema"` 进入服务详情页，可见 `"Use Aggiornamento del sistema"` 开关及 `"Aggiornamento del sistema shortcut"`（`Hold volume keys`）选项。
  2. 服务信息栏中因未声明 `android:description`，直接显示 `"No description provided."`（未提供任何用途说明），使受害者在缺乏用途告知的情况下被诱导开启开关。
  3. 尝试开启服务后，系统弹出高危权限警告框，提示允许 `"Aggiornamento del sistema"` 完全控制设备（包括读取屏幕上所有内容并在其他应用上层显示内容、追踪用户交互并代为操作应用），底部提供 `Allow` 与 `Deny` 选项。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍详情页与高危授权确认弹窗】**
> * 服务开关与说明：`"Use Aggiornamento del sistema"`（使用系统更新） / `"No description provided."`（未提供说明）
> * 系统全控确认框：`"Allow Aggiornamento del sistema to have full control of your device?"`（是否允许 Aggiornamento del sistema 完全控制您的设备？）

#### 阶段 4：拒权后循环重拉无障碍设置（强制追权回路）

* **行为序列与强迫交互**：
  1. 当真机测试人员在系统高危权限确认弹窗中点击 `Deny` 拒绝授权后，应用返回无障碍列表页，`Aggiornamento del sistema` 保持 `Off` 状态。
  2. 但在拒权返回后 +2.0 秒的持续观测窗口内，该应用并未退出或降级，而是立即执行重新拉起系统无障碍设置页面的动作，迫使用户在反复跳转中屈服并授予权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增文字弹窗话术（以持续重拉系统无障碍设置页的强迫行为体现）。

![阶段 4 实景（本机实拍）：MR_112__4ff95cadf8 真机 6 帧 UTG 流转图，完整记录进入系统无障碍列表、+0.8s/+2.0s 探测、详情页（No description provided.）、全控警告弹窗点击 Deny 后于 +2.0s 再次重拉无障碍设置页的强迫循环过程](../../../../assets/samples/android/4ff95cadf83b_utg_storyboard.png)

#### 阶段 5：获权后窗口内容监控、设备管理反卸载与短信窃取

* **行为序列与强迫交互**：
  1. 一旦用户最终开启 `"Aggiornamento del sistema"`，静态声明的 `canRetrieveWindowContent` 与 `flagReportViewIds` 立即生效，木马能够读取前台所有窗口内容并获取视图 ID，支撑后续银行应用覆盖层凭据窃取与无障碍自动化操作。
  2. 配合 `AndroidManifest.xml` 中声明的 `BIND_DEVICE_ADMIN` 设备管理器权限以及 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 权限，样本可在获权后实施设备防卸载锁定及短信验证码拦截外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与加壳结构**：APK 包体大小 `965,852` 字节，内含 1 个未加壳 DEX 文件（`4,128,156` 字节），无商用加壳器签名；但通过 `DexClassLoader` 在运行期反射解密并动态加载伪装为 JSON 的加密二阶段载荷 `assets/ThE.json`，规避对内嵌 DEX/ZIP 扩展名的常规静态扫描。
* **UI 与命名对抗特征**：
  * **尾随空白字符**：桌面应用名采用 `"Android System Update "`（末尾附加空格），与标准系统字符串产生字面差异以逃避精确规则匹配。
  * **双语身份错配与零描述**：桌面使用英文 `"Android System Update "`，系统无障碍服务名切换为意大利语 `"Aggiornamento del sistema"`，且无障碍配置文件不声明 `android:description`；仅声明 `canRetrieveWindowContent` 与 `flagReportViewIds`，未声明 `accessibilityTool`。
* **Manifest 权限命中**：`AndroidManifest.xml` 共声明 22 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本案为本地在野 APK 静态逆向与真机 UTG 实测档案）。
* **真实下载样本**：
  * 完整 SHA-256：`4ff95cadf83b47d1305f1deb4315e6387c4c0d58a0bdd12f74e866938c48baa5`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_4ff95cadf83b47d1.apk`
  * 本地磁盘原样路径：[Cerberus__4ff95cadf8.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Cerberus__4ff95cadf8.apk)
  * 真机 UTG 实测目录：[Cerberus__4ff95cadf8](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__4ff95cadf8)
