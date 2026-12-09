# [sample] Crocodilus 冒充波兰「IKO Lokata」银行存款应用无障碍木马（`unrelated.hamburger`）

* **攻击类型**：高危权限诱导 · 冒充本土银行理财产品与 Android 无障碍权限诱导、加密二阶段银行窃密（`Crocodilus`）
* **活跃时间与地区**：2025 年捕获 · 针对波兰银行储户（冒充波兰主流银行 `IKO` 旗下 `IKO Lokata` 存款产品，原档案未披露具体发案数与涉案金额）
* **涉事软件与样本**：伪装应用名 `IKO Lokata`（系统无障碍列表服务名亦为 `IKO Lokata`）、包名 `unrelated.hamburger`、体积 `2,269,076` 字节、恶意家族 `Crocodilus`、声明高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 及短信收发读取全套权限、随机混淆组件 `yXfRIQHtIHgw` / `mCrlHbKuUbzQ` / `woHOKBMFI`、加密载荷 `assets/encroc1.dex` / `assets/encroc2.dex` 及 `assets/lib1.so`–`lib7.so`、SHA-256 `801f956057aa608c7393b2fcca9b731c610c6bd5e14f4f3c1d64e8f211828319`（本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Crocodilus_801f956057aa608c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充波兰银行存款产品投递与桌面启动伪装

* **行为序列与强迫交互**：
  1. 攻击者将木马桌面名称与无障碍服务名称伪装为波兰 `IKO` 银行的定期存款产品 `IKO Lokata`，精准面向波兰银行用户分发，而包名则采用毫无关联的随机英文词组合 `unrelated.hamburger`。
  2. 在真机 UTG 动态运行中，应用从启动器页面跳转进入随机命名 Activity `yXfRIQHtIHgw`，随后弹出无障碍权限引导卡片；部分交互过程中呈现 Google 搜索/Chrome 图标占位与多语言混合特征。
* **真实诱骗原话 / 界面文案**：
  * 桌面与系统无障碍列表显示名称：「IKO Lokata」。

#### 阶段 2：端内弹窗诱导开启无障碍权限

* **行为序列与强迫交互**：
  1. 进入 `yXfRIQHtIHgw` 页面后，木马弹出白底圆角权限引导卡片，顶部出现失效的 `Chrome Icon` 占位符，标题直接声称需要授予无障碍权限才能使应用正常运行。
  2. 卡片底部提供醒目的渐变按钮 `Enable Accessibility` 引导用户跳转系统无障碍设置，并在按钮下方附加小字指引说明无障碍设置的系统路径；同时无障碍配置缺失 `android:description`，系统列表仅展示 `IKO Lokata` 品牌名而无用途说明。
* **真实诱骗原话 / 界面文案**：

> **【真机实采端内无障碍诱导卡片原话（Activity: `yXfRIQHtIHgw`）】**
> * `"Accessibility Permission Required"`（需要无障碍权限）
> * `"You need to grant accessibility permission for the app to function properly."`（您需要授予无障碍权限，应用才能正常运行。）
> * 按钮文案：`"Enable Accessibility"`（启用无障碍）
> * 底部引导说明：`"Accessibility settings can be found under installed applications or in the Accessibility section."`（无障碍设置可在已安装应用或无障碍功能栏中找到。）

![阶段 2 实景（本机实拍 · 真机 UTG 全链路）：8 步实采画面展示从桌面查找「IKO Lokata」至随机 Activity yXfRIQHtIHgw 弹出「Accessibility Permission Required / Enable Accessibility」无障碍诱导弹窗](../../../../assets/samples/android/801f956057aa_utg_storyboard.png)

#### 阶段 3：设备管理员驻留与二阶段加密银行覆盖窃密

* **行为序列与强迫交互**：
  1. 清单同时申请 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 与短信收发读取全套权限，获权后具备屏幕接管、防卸载与短信 OTP 拦截能力。
  2. 真正的银行覆盖层与金融窃密逻辑封装于 AES 加密二阶段载荷（伪装为 `.dex` 与 `.so`）中运行期解密执行；APK 主包内未发现静态明文 HTML 覆盖层，但静态字符串可命中 `password`、`signin`、`bank` 等凭据与银行特征词。
* **真实诱骗原话 / 界面文案**：原文未披露加密二阶段解密后的具体银行登录覆盖页话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与加密载荷布局**：
  * 本地 APK 实测共 `447` 个 ZIP 条目，包含 `3` 个 DEX 文件（主 `classes.dex`、`assets/encroc1.dex`、`assets/encroc2.dex`）与 `7` 个伪装 `.so` 库文件（`assets/lib1.so`–`lib7.so`）。
  * 包内 `html_assets` 为空，静态字符串提取命中 `password`、`signin`、`bank`；加密载荷使得完整银行 UI 与无障碍实现无法在静态阶段直接展开。
* **组件与清单混淆特征**：
  * 包名：`unrelated.hamburger`；随机词混淆类名：`mCrlHbKuUbzQ`、`woHOKBMFI`、`yXfRIQHtIHgw`。
  * 清单中声明多个 `activity-alias` 与大量干扰性组件，且无障碍服务缺失 `android:description` 字段。
  * 高敏权限：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 及短信读取/接收/发送全套权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附公开网页报告 URL（源自本地在野 Android 样本池静态逆向与真机 UTG 实测档案）。
* **真实下载样本**：
  * SHA-256：`801f956057aa608c7393b2fcca9b731c610c6bd5e14f4f3c1d64e8f211828319`
  * 本地 APK 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Crocodilus_801f956057aa608c.apk`
