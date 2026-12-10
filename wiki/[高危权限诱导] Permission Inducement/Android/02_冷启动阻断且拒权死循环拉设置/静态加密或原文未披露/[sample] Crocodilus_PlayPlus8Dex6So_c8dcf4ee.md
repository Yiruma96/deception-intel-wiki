# [sample] Crocodilus 伪装「Play-Plus」薄壳加密投递器与无障碍木马（`untitled.lividly.disobey`）

* **攻击类型**：高危权限诱导 · 伪装应用商店薄壳一阶段投递器与 Android 无障碍服务滥用（`Crocodilus`）
* **活跃时间与地区**：2025 年捕获 · 面向 Android 用户的银行/钱包窃密木马家族实测样本（原档案未披露具体受害国别、发案数与涉案金额）
* **涉事软件与样本**：伪装应用名 `Play-Plus`（借用 Google Play 命名格式，系统无障碍列表服务名亦为 `Play-Plus`）、包名 `untitled.lividly.disobey`、体积 `2,277,512` 字节、恶意家族 `Crocodilus`、声明高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 及短信收发读取全套权限、内嵌加密载荷 `assets/encroc1.dex`、`assets/encroc2.dex` 及 6 个 `assets/lib*.so`、无障碍配置文件 `kbkcr.xml`、SHA-256 `c8dcf4ee90bbfbd52c182aa80974381871fbc2f9b34b4e81dbcc4eed9777212e`（本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Crocodilus_c8dcf4ee90bbfbd5.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借用 Google Play 命名格式伪装商店应用投递

* **行为序列与强迫交互**：
  1. 样本以 `Play-Plus` 作为桌面显示名称与无障碍服务名称，模仿 Google Play 商店或官方工具组件身份诱导安装，而底层包名 `untitled.lividly.disobey` 及所有类名、Activity 名（如 `stFBYYqPUQcMSB`）均为随机英文单词或乱码拼接，与品牌毫无语义关联。
  2. 主包 DEX 极度瘦身，仅保留约 35 个随机命名类与 AES 解密及反射加载逻辑，将二阶段核心载荷封装进加密 DEX 与伪装 `.so` 资源中；在真机自动化 UTG 实测中极易静默休眠，表现为不主动触发无障碍引导页的反沙箱特征。
* **真实诱骗原话 / 界面文案**：原文未披露本样本明文弹窗原话（包内静态 HTML 资产为空，二阶段钓鱼 UI 位于加密载荷内；静态字符串仅见 `password`、`bank` 等关键词与系统无障碍列表服务名「Play-Plus」）。

![阶段 1 实景（同序列机制参照 · 真实真机 UTG 参照）：多帧真机 UTG 流转展示伪装金融安全组件请求后台常驻（「Let app always run in background?」）及反复弹出「Permission required」引导进入系统无障碍设置页](../../../../assets/samples/android/21a682236b42_utg_storyboard.png)

#### 阶段 2：冷启动强跳系统设置与无说明无障碍授权诱导

* **行为序列与强迫交互**：
  1. 解密加载二阶段逻辑后，木马通过冷启动阻断与不可取消弹窗持续引导用户前往系统设置开启无障碍服务。
  2. 无障碍配置文件 `kbkcr.xml` 刻意省略 `android:description` 与 `android:summary`，导致系统无障碍列表中 `Play-Plus` 服务说明为空白，用户无法判断真实用途；同时未声明 `android:isAccessibilityTool`，即便 Android 13+ 弹出受限风险提示仍尝试通过跨窗指引完成授权。
* **真实诱骗原话 / 界面文案**：原文未披露本样本加密二阶段内的具体提示原话。

![阶段 2 实景（同序列机制参照 · 真实真机 UTG 参照）：系统设置页顶部并发叠加跨窗通知卡（「Update / Attention required」），同时中央弹出「Let app always run in background?」对话框持续催权](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：高危权限接管与二阶段加密窃密边界

* **行为序列与强迫交互**：
  1. 清单中同时声明了 `BIND_ACCESSIBILITY_SERVICE`（申请窗口内容读取与手势执行能力）、`BIND_DEVICE_ADMIN`（设备管理员防卸载）、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 及短信读取/接收/发送权限。
  2. 获取高危权限后，通过二阶段解密模块执行目标应用识别、银行/钱包覆盖层钓鱼及助记词或验证码窃取；因该样本实际 HTML 覆盖层资产不在主包静态明文中，具体覆盖层页面依赖加密载荷运行期解密或远程下发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 容器与多段加密结构**：
  * 本地 APK 字节实测共包含 `452` 个 ZIP 条目，包含 `3` 个 DEX 文件（主 `classes.dex`、`assets/encroc1.dex`、`assets/encroc2.dex`）与 `6` 个伪装动态库命名的加密文件（`assets/lib*.so`），主 DEX 仅含约 35 个随机命名类负责 AES 解密与动态反射加载。
  * 静态无内置 HTML 覆盖层文件（`html_assets` 为空），仅命中 `password`、`bank` 等基础字符串。
* **无障碍清单与混淆特征**：
  * 配置文件：`kbkcr.xml`（省略 `android:description` 与 `android:summary`，未声明 `android:isAccessibilityTool`）。
  * 随机混淆类名示例：`stFBYYqPUQcMSB`。
  * 清单核心高敏权限：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、短信收发读取全套权限、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附公开网页报告 URL（源自本地在野 Android 样本池静态逆向与真机 UTG 实测档案）。
* **真实下载样本**：
  * SHA-256：`c8dcf4ee90bbfbd52c182aa80974381871fbc2f9b34b4e81dbcc4eed9777212e`
  * 本地 APK 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Crocodilus_c8dcf4ee90bbfbd5.apk`
