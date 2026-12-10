# [sample] 2021年 Brata 银行木马实样（Privacy Titan）：伪造 Google 签名与极简权限、35秒循环叠加5秒自消引导层

* **攻击类型**：Android 移动银行木马 / 无障碍服务权限诱导与隐藏图标驻留
* **活跃时间与地区**：2021 年在野活跃（MalRadar 2014–2021 样本池，关联 McAfee 披露的巴西及美西地区 `BRATA` 银行木马活动）；语言含英文与葡萄牙语（`Serviço de Atualização`）；具体感染量与涉案金额未披露。
* **涉事软件与样本**：
  * **恶意家族**：`BRATA`（关联事件：巴西银行木马 `BRATA` 系列无障碍窃密活动）
  * **伪装身份**：桌面显示名 `Privacy Titan`（隐私工具外壳），系统无障碍列表服务名 `Serviço de Atualização`（葡萄牙语「更新服务」）
  * **包名与目标版本**：`com.privacytitan.android`（`targetSdk=29`）
  * **签名证书**：证书条目 `META-INF/GOOGPLAY.RSA`，Subject 伪装填写为 `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`
  * **远端配置机制**：通过 `f.a(4530)` 解密远端 URL 下载文本，经 Base64 解码与逐字符 `XOR 0x08` 还原目标应用包名 JSON 数组（具体远端域名与 UI 加密文本未在静态还原中暴露）
  * **高危权限与能力位**：`AndroidManifest.xml` 实测声明 7 项权限（极简权限核心摘要记为 4 项），包含 `BIND_ACCESSIBILITY_SERVICE`、`INTERNET`、`FOREGROUND_SERVICE`、`WAKE_LOCK` 等；无障碍配置声明 `canRetrieveWindowContent=true`、`canPerformGestures=true`、`isAccessibilityTool=false`，监听范围为全局通配
  * **文件体积与哈希**：APK 体积 `1,262,105` 字节（含 1 个未加壳 `classes.dex`，`620,196` 字节）；APK SHA-256：`d9bc87ab45b0c786aa09f964a8101f6df7ea76895e2e8438c13935a356d9116b`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Brata_d9bc87ab45b0c786.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：侧载伪装与极简权限入口投递

* **行为序列与强迫交互**：
  1. 样本以隐私保护工具 `Privacy Titan` 为外衣，使用 `META-INF/GOOGPLAY.RSA`（证书组织字段冒充 `Google Inc.`）签名，仅声明极简权限集以降低静态权限数量告警。
  2. 安装后，应用在冷启动 `MainActivity.onCreate()` 首先校验魔数开关 `o.a("synolo") == 1149306941` 与包名/签名正则表达式 `b.a().matches(f.a(1484))`，确认非沙箱异常环境后启动线程 `MainActivity$c` 拉取远端目标应用包名清单。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器应用名称】**
> * `"Privacy Titan"`（隐私泰坦——伪装隐私安全工具）

#### 阶段 2：冷启动双按钮引导页触发 35 秒无终止定时器

* **行为序列与强迫交互**：
  1. 冷启动主界面 `MainActivity`（布局 `2131361820`）加载由 `f.a(8378)` 从加密资产 `assets/arakeem` 或 `assets/cfirraw` 解密的正文内容（静态不可明文还原），下方展示「取消」（`2131165276`）与「继续」（`2131165311`）两个按钮。
  2. 用户一旦点击「继续」（`MainActivity$b.onClick`），应用即向 `SharedPreferences` 写入标记 `"rathefa" = true`，并立即调度一个 **0 延迟、35,000 毫秒周期** 的 `Timer` 任务 `MainActivity$d`；即便此后点击取消按钮，也仅调用 `finish()` 结束当前页面，无法停止已启动的后台定时器。
* **真实诱骗原话 / 界面文案**：冷启动正文文案存储于加密二进制资产 `assets/arakeem` 与 `assets/cfirraw`（经 `f.a(8378)` 运行期解密），静态分析未还原原文逐字内容。

![阶段 2–3 实景（同行为序列真机 UTG 参照）：9 步真机 UTG 流转（`Exobot` 家族 `BAWAG PSK Security` 样本对照，展示后台常驻请求后弹出 `Permission required` 诱导框、跳转系统 `Accessibility` 服务列表与服务详情页，并在拒权返回后循环重弹授权引导的交互序列）](../../../../assets/samples/android/21a682236b42_utg_storyboard.png)

#### 阶段 3：跳转系统无障碍页并压栈 5 秒自动消失引导遮罩

* **行为序列与强迫交互**：
  1. `MainActivity$d.run()` 每隔 35 秒读取 `Settings.Secure.enabled_accessibility_services` 检测自身无障碍组件是否开启；若未开启，即调用 `MainActivity.a(ctx)`（结合 `Build.MANUFACTURER` 解密厂商定制设置页 `ComponentName` 或默认无障碍设置 Action，以 `flags = 0x10818000` 启动）将用户拉入系统无障碍设置页。
  2. 紧接着 `Thread.sleep(1000)` 等待 1 秒后，样本立即拉起自有引导页 `com.privacytitan.JodampActivity`（空 `taskAffinity`，布局 `2131361821`）直接压栈覆盖在系统无障碍设置页上方。
  3. `JodampActivity` 引导页展示服务名称 `Serviço de Atualização` 及来自加密资产的分步引导正文；其 `onResume()` 注册 `postDelayed(5000)` 定时关闭，整块 `FrameLayout` 也可点击关闭，为用户提供约 5 秒阅读窗口后自动 `finish()` 退回底层的系统无障碍列表，促使受害者按引导开启名为「更新服务」的条目。
  4. 系统无障碍列表中该服务 `service_iletes_cfg.xml` 刻意不声明 `android:description`，不向用户展示任何读屏与模拟点击风险提示；且服务 `intent-filter` 设置 `priority=999` 抢占。
  5. 若用户返回或未开启开关，35 秒后 `MainActivity$d` 将再次重复「跳转设置页 + 压栈 5 秒自消引导页」的死循环，直至服务成功开启。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项及压栈引导页 `JodampActivity` 复用名称（葡萄牙语原文）】**
> * `"Serviço de Atualização"`（更新服务——伪装系统更新组件名；其余 `JodampActivity` 分步指引正文位于加密资产中，运行期由 `f.a(9310)`、`f.a(8608)`、`f.a(3387)` 解密渲染）

![阶段 3 实景（同行为序列真机 UTG 参照）：7 步真机 UTG 流转（`Oscorp` 家族 `Protezione Cliente` 样本对照，展示系统 `Accessibility` 服务详情页缺失功能描述 `No description provided.` 及弹出 `Allow ... to have full control of your device?` 系统完全控制确认框的真实系统交互页面）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：获权后反射隐藏桌面图标与后台自动化窃密

* **行为序列与强迫交互**：
  1. 一旦用户开启 `Serviço de Atualização`，无障碍服务 `com.privacytitan.IletesSvc.onServiceConnected()` 立即检查 `SharedPreferences("rathefa") == true` 并启动子线程调用 `MainActivity.b(Context)`。
  2. `MainActivity.b()` 通过反射检查并调用 `PackageManager.setComponentEnabledSetting(component, 2, 1)`（即 `COMPONENT_ENABLED_STATE_DISABLED` 与 `DONT_KILL_APP`），将桌面启动器 `MainActivity` 图标静默隐藏，增加受害者排查和卸载难度。
  3. 随后无障碍事件回调 `onAccessibilityEvent` 将事件交由 `a.a(4151, event)` 处理，结合全通配监听、窗口内容读取（`canRetrieveWindowContent`）和手势模拟（`canPerformGestures`）实施后台操控与敏感信息窃取（DEX 字符串可见 `password`、`login` 等凭据关键字，但静态无内嵌网页覆盖层 HTML）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **极简权限面与伪装签名**：
  * `AndroidManifest.xml` 实测仅声明 7 项权限（`INTERNET`、`BIND_ACCESSIBILITY_SERVICE`、`FOREGROUND_SERVICE`、`WAKE_LOCK` 等），无常规银行木马常见的大规模短信/通话录/存储权限堆砌，未触发基于静态权限数量阈值的拦截。
  * 签名文件为 `META-INF/GOOGPLAY.RSA`，Subject 组织字段伪填 `Google Inc.`。
* **双重加密资产与整数数组解混淆**：
  * 样本无商用加壳（1 个完整 `classes.dex`，`620,196` 字节），无 `.so` 与 HTML 资源；全部引导正文存放在加密二进制 `assets/arakeem` 与 `assets/cfirraw`（约 2.8 KB 级），运行期经索引函数 `f.a(int)` 解密读取。
  * 无明文 `ACTION_ACCESSIBILITY_SETTINGS` 字符串：跳转 Intent Action、厂商自定义设置页 `ComponentName` 与 `Settings.Secure.enabled_accessibility_services` 键名全部以整数数组在运行期解混淆拼装；远端目标应用清单 URL 由 `f.a(4530)` 解密，拉取文本后按 Base64 + `XOR 0x08` 解码为 JSON。
* **系统无障碍配置隐瞒与图标隐藏锚点**：
  * `res/xml/service_iletes_cfg.xml` 声明 `canRetrieveWindowContent=true` 与 `canPerformGestures=true`，但完全省略 `android:description`；`res/values/strings.xml` 中 `service_name`（`0x7F0C0020`）为 `Serviço de Atualização`，与应用 `android:label`（`0x7F0C001B`：`Privacy Titan`）割裂。
  * 核心方法锚点：`com.privacytitan.MainActivity#onCreate`（环境校验与远端配置线程 `MainActivity$c`）、`MainActivity$b#onClick`（启动 35s `Timer`）、`MainActivity$d#run` 与 `MainActivity#a`（35s 轮询重拉）、`com.privacytitan.JodampActivity#onResume`（`postDelayed(5000)` 自消遮罩）、`com.privacytitan.IletesSvc#onServiceConnected` → `MainActivity#b`（反射 `setComponentEnabledSetting` 隐藏桌面图标）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BRATA Keeps Sneaking Into Google Play, Now Targeting USA and Spain (McAfee Labs / MalRadar 关联事件源)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/brata-keeps-sneaking-into-google-play-now-targeting-usa-and-spain/?hilite=%27Android%27%2C%27Malware%27)
* **真实下载样本**：
  * MalRadar 2014–2021 恶意样本归档（2021 年样本），SHA-256：`d9bc87ab45b0c786aa09f964a8101f6df7ea76895e2e8438c13935a356d9116b`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Brata_d9bc87ab45b0c786.apk`
  * 本地原始样本库：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__d9bc87ab45.apk`
