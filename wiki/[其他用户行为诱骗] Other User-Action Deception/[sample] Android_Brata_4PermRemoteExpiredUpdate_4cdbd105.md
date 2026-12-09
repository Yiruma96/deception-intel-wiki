# [sample] Android_Brata_4PermRemoteExpiredUpdate_4cdbd105（BRATA「Out Protect」假「应用已过期」远端弹窗诱开更新服务无障碍及全屏黑遮罩隐身实样）

* **攻击类型**：移动银行木马 / 安卓假应用过期更新弹窗诱导无障碍与全屏悬浮遮罩阻断（`int[]` 位运算与 Base64+XOR 字符串混淆 + 远端下发目标应用清单 + 获权后加载远端载荷并自隐藏图标）
* **活跃时间与地区**：2021 年样本（来源池：`MalRadar_2014_2021`；代码内置 `ptBR` 巴西葡萄牙语环境门控，仅在巴西葡语设备触发攻击分支，关联 McAfee Labs 2021 年披露的 BRATA 跨区域活动）；原文未单独披露本单一实样的发案数与涉案金额
* **涉事软件与样本**：伪装桌面显示名 `Out Protect`；被冒充诱饵目标应用 `WhatsApp`（由远端清单匹配触发）；伪装无障碍服务 `com.outprotect.IndlisySvc`（列表名 `Serviço de Atualização`，`android:description` 为空数组）；包名 `com.outprotect.android`（`targetSdk=29`，体积 `1,220,589` 字节，463 个 ZIP 条目，单 `classes.dex` `624,468` 字节，无商业加壳）；签名证书 `META-INF/GOOGPLAY.RSA`（伪造 Google 主题：`CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`）；恶意家族 `Brata`；逆向台账记录的远端 C2 与二阶段载荷路径：`https://tastiem.com/a/a.php` 与远程 `classes.zip`；权限配置：原报告归类为 4 权限极简轮廓，静态清单实测声明 7 项权限（涵盖 `BIND_ACCESSIBILITY_SERVICE`、`FOREGROUND_SERVICE`、`WAKE_LOCK`、`INTERNET` 及两项定位权限等）；SHA-256 `4cdbd105ab8117620731630f8f89eb2e6110dbf6341df43712a0ec9837c5a9be`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Brata_4cdbd105ab811762.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动 `ptBR` 语言门控与虚假「应用安全扫描」预热

* **行为序列与强迫交互**：
  1. 样本主事件归档关联巴西银行木马诱导架构（`[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案`）。受害者安装伪装工具 `Out Protect` 并首次打开 `com.outprotect.MainActivity` 后，`MainActivity#onCreate` 先通过 `b.b.b#a` 检查系统语言是否为 `ptBR`（巴西葡萄牙语），非目标语言环境不触发后续分支。
  2. 通过语言门控后，应用立即启动检测线程 `MainActivity$c.run`，屏幕提示「正在检查应用」，同时向远端服务器 `https://tastiem.com/a/a.php` 请求 Base64+XOR 混淆的目标应用 JSON 清单，并在本地通过 `PackageManager` 逐一核对受害者手机是否已安装对应金融或即时通讯应用，整个检测过程无跳过或取消入口。
* **真实诱骗原话 / 界面文案**：

> **【冷启动应用扫描状态文案（MainActivity 原生界面）】**
> * `"Verificando aplicativos."`（正在检查应用。）

#### 阶段 2：伪造「WhatsApp 已过期」原生弹窗恐吓逼迫更新

* **行为序列与强迫交互**：
  1. `MainActivity$c$b.run` 根据本地包名排查结果动态渲染原生提示弹窗，全程不依赖本地 HTML 或 WebView。
  2. 若检测到目标应用（例如 `WhatsApp`）已安装，弹窗随即恐吓受害者称该应用已过期并点名展示目标应用名，底部仅提供单一正向按钮 `"Atualizar Agora!"`（立即更新！），台账证据未见取消或跳过按钮；若未命中清单，则展示良性掩护弹窗「恭喜 / 未发现任何问题」以规避非目标环境审查。
* **真实诱骗原话 / 界面文案**：

> **【命中目标应用时的假过期恐吓弹窗（MainActivity$c$b.run 渲染）】**
> * `"O aplicativo abaixo encontra-se desatualizado."`（下列应用已过期。）
> * `"WhatsApp"`（被点名冒充已过期的目标应用）
> * `"Atualizar Agora!"`（立即更新！）
>
> **【未命中目标应用时的掩护分支弹窗】**
> * `"PARABÉNS / Nenhum problema foi encontrado."`（恭喜 / 未发现任何问题。）

#### 阶段 3：厂商分支直跳无障碍设置并压栈自家引导遮罩层

* **行为序列与强迫交互**：
  1. 受害者点击 `"Atualizar Agora!"` 后并不执行任何应用更新，而是触发 `MainActivity$b.onClick` 在偏好设置写入标志位 `rathefa=true`。
  2. 随后 `MainActivity$d.run` 读取系统 `accessibility_enabled` 与 `enabled_accessibility_services` 判定自身尚未获权，随即调用 `MainActivity.a(Context)` 按 `Build.MANUFACTURER` 分流跳转：三星设备定向拉起 `com.samsung.accessibility/com.samsung.accessibility.Activities$InstalledServicesSettings` 组件，其余机型回落至 `android.settings.ACCESSIBILITY_SETTINGS`。
  3. 跳转系统无障碍列表的同时，程序立即在设置页之上压栈启动自家引导页面 `com.outprotect.LipicaeActivity#onCreate`，展示 `"Clique no botão para habilitar"` 与 `"Desativado"` 指示状态催促点击启用；而系统列表中服务 `com.outprotect.IndlisySvc` 仅显示误导性标签 `"Serviço de Atualização"`（更新服务），其 `android:description` 为空数组，隐瞒任何实际权限用途说明。
* **真实诱骗原话 / 界面文案**：

> **【压栈引导页与系统无障碍列表文案（LipicaeActivity & AndroidManifest.xml）】**
> * `"Clique no botão para habilitar"`（点击按钮以启用）
> * `"Desativado"`（已停用）
> * `"Serviço de Atualização"`（更新服务，系统无障碍列表项名称；描述栏为空）

#### 阶段 4：获权后全屏黑色悬浮遮罩掩护载荷加载与图标自隐藏

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `"Serviço de Atualização"`，系统回调 `com.outprotect.IndlisySvc#onServiceConnected` 读取到 `rathefa=true` 后，立刻启动 `IndlisySvc$a.run` 下载远端 `classes.zip` 并反射加载执行后续银行窃密/远控载荷（`IndlisySvc` 具备 `canRetrieveWindowContent=true` 与 `canPerformGestures=true` 且不限定 `packageNames`）。
  2. 与此同时，`MainActivity.b(Context)` 反射调用 `setComponentEnabledSetting` 将 `MainActivity` 置为 `DISABLED` 并 `finish()`，使 `Out Protect` 图标从桌面启动器与最近任务中彻底消失。
  3. 同时 `b.b.c.run` 调用 `WindowManager.addView(type=2032)` 在屏幕最顶层挂载带有 `FLAG_NOT_FOCUSABLE | FLAG_NOT_TOUCHABLE` 属性的全屏黑色悬浮遮罩，仅显示 `"Instalando..."` 阻塞受害者视线与触摸操作，掩盖后台载荷下载与反射装载过程。
* **真实诱骗原话 / 界面文案**：

> **【获权后全屏黑色悬浮遮罩文案（b.b.c.run WindowManager type=2032）】**
> * `"Instalando..."`（正在安装...）

---

### 真实样本静态逆向与代码对抗特征

* **分步引导与自隐藏代码锚点**：
  * `com.outprotect.MainActivity#onCreate` / `MainActivity$c#run` / `MainActivity$c$b#run`：实现 `ptBR` 语言门控、本地包名扫描及原生命中/未命中双分支弹窗。
  * `com.outprotect.MainActivity$b#onClick` / `MainActivity$d#run` / `MainActivity#a(Context)`：根据 `Build.MANUFACTURER` 区分三星组件与标准 `ACCESSIBILITY_SETTINGS` 跳转。
  * `com.outprotect.LipicaeActivity#onCreate`：压栈于真实系统设置页之上的原生引导提示界面。
  * `com.outprotect.IndlisySvc#onServiceConnected` / `IndlisySvc$a#run` / `MainActivity#b(Context)` / `b.b.c#run`：获权后下载 `classes.zip` 反射装载、反射禁用启动器入口及挂载 `WindowManager` `type=2032` 不可交互黑屏遮罩。
* **字符串与身份伪装对抗**：
  * 关键字符串采用 `int[]` 位运算结合 Base64+XOR 混淆存储，仅在运行时解密还原出远端接口、目标清单及弹窗提示文案（未写入 `strings.xml`）。
  * 签名文件 `META-INF/GOOGPLAY.RSA` 伪造 `O=Google Inc.` 证书主题；`IndlisySvc` 在 Manifest 中配置 `android:description` 为空数组，服务标签 `"Serviço de Atualização"` 与包名/应用名 `Out Protect` 无语义关联。
* **静态字节边界说明**：离线静盘解析显示 APK 含单个 `classes.dex`（`624,468` 字节，无商业加壳特征），463 个 ZIP 条目中无静态 `html_assets` 或明文静态 C2 URL，`classes.dex` 内仅命中 `"password"`/`"login"` 等通用词字符串（无静态伪造登录页 HTML）；上述 `https://tastiem.com/a/a.php`、远端 `classes.zip` 及动态诱饵文案源自对同一样本既有的深度方法级逆向台账记录，完整远端加载行为需结合运行期动态环境复现。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BRATA Keeps Sneaking into Google Play, Now Targeting USA and Spain (McAfee Labs)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/brata-keeps-sneaking-into-google-play-now-targeting-usa-and-spain/?hilite=%27Android%27%2C%27Malware%27)
* **真实下载样本**：
  * `Brata`（`com.outprotect.android` / `Out Protect`）：本地 `MalRadar_2014_2021` 实样 SHA-256 `4cdbd105ab8117620731630f8f89eb2e6110dbf6341df43712a0ec9837c5a9be`（样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Brata_4cdbd105ab811762.apk`；本地归档备份：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__4cdbd105ab.apk`）
