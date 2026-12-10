# [sample] Cerberus 桌面全空格隐身并伪装土耳其语安卓更新诱导无障碍与强锁擦机权限实样（8beae1f6）

* **攻击类型**：密码框诱导（Credential Phishing） · Android 银行木马桌面空白隐身、一阶段异或解密反射加载二阶段 DEX、土耳其语假“Android 更新”诱导无障碍权限、拒权死循环重弹与设备管理器防卸载/擦机胁迫
* **活跃时间与地区**：2023–2025 年（旧档案记首次发现于 `2023`，样本池归档标记为 `2025`） · 土耳其及欧洲多国（界面引导与服务伪装均使用土耳其语 `Android Güncelleme`） · 单个样本一阶段 DEX 共 `2,686,900` 字节（声明 33 项权限，内嵌 2 份 HTML/JS 资产，真机 UTG 实测 9 步跑通）；旧档案未披露全网总感染量与涉案金额
* **涉事软件与样本**：桌面隐身显示名 `                           `（连续纯 ASCII 空格，旧档案实测为 27 个空格，审计纪要亦记为空名隐身）；系统无障碍与设备管理器伪装标签 `ANDROID GUNCELLEME` / `Android Güncelleme`（土耳其语“Android 更新”）；包名 `com.cave.series`（`minSdk=25` / `targetSdk=30`）；调试签名证书 `CN=Android Debug, O=Unknown`（`2013-12-31` 默认调试私钥）；恶意家族 `Cerberus`；一阶段壳类 `DAqUrXn`、`YWoWjQcQfIlXjPdByPs`；二阶段核心组件 `com.qyqnmuqtrwcsxf.nnjuaiupnwe.zfgefrltz`（`MAIN/LAUNCHER` + `android.app.role.SMS`）、无障碍服务 `com.qyqnmuqtrwcsxf.nnjuaiupnwe.aorgjkpdws.fuacmnhqmbbj`（`res/xml/ykoojnc.xml`）、设备管理器接收器 `com.qyqnmuqtrwcsxf.nnjuaiupnwe.rsw.sozjrrawore`（`res/xml/hcvtxkwgwp.xml`）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`；SHA-256 `8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_8beae1f6b21c_8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_8beae1f6b21cec17.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：桌面全空格隐身与一阶段反射加载加密二阶段 DEX

* **行为序列与强迫交互**：
  1. 受害者侧载安装 `com.cave.series` 后，其 `AndroidManifest.xml` 中 `<application android:label>` 硬编码为纯空白空格串（实测 27 个空格），导致桌面图标名称完全空白隐身，令受害者事后难以在桌面按名称查找卸载，且多个辅助 Activity 叠加 `android:label=""`、`Theme.NoDisplay` 与 `excludeFromRecents="true"` 消除最近任务栏残留。
  2. 进程启动瞬间，`DAqUrXn.attachBaseContext()` 先调用 `privatepledge` / `sessionunlock`（`Context.getDir`）创建私有目录，随后经 `walnutjoy -> YWoWjQcQfIlXjPdByPs.digitalhabit()` 从异或密文解出 `android.app.ActivityThread`（`despairarmed`）与 `LoadedApk`（`wetwhen`），通过 `phrasedecorate()` 利用 `Field.set` 篡改 `ClassLoader` 字段，并由 `crashworry()` 反射构造 `DexClassLoader` 动态装载私有目录下的加密二阶段 DEX。
* **真实诱骗原话 / 界面文案**：应用桌面图标名称为空白空格，无可见诱导文案。

#### 阶段 2：冷启动直弹土耳其语“Android 更新”无障碍诱导页

* **行为序列与强迫交互**：
  1. 二阶段载荷装载完成后，入口组件 `zfgefrltz`（同时声明 `android.app.role.SMS`）冷启动直接弹出全屏土耳其语引导页，顶部标题栏显示 `Android Güncelleme`（Android 更新），正文分两条指令要求用户在下一屏幕必须授予无障碍权限，并点名点击已安装服务列表中的 `Android Güncelleme`。
  2. 页面下方仅提供单一按钮 `Devam Et`（继续），无任何取消、跳过或稍后选项。
* **真实诱骗原话 / 界面文案**：

> **【冷启动土耳其语伪造系统更新引导页（真机实测画面）】**
> * 顶部标题：`"Android Güncelleme"`（Android 更新）
> * 正文说明：`"Bir sonraki ekranda erişilebilirlik izni vermeniz gerekmektedir. 1. Devam Et Tıklayınız 2. Yüklü servisler menüsünde veya Android Güncelleme'ye tıklayınız."`（在下一屏幕中您需要授予无障碍权限。1. 请点击“继续”；2. 在已安装服务菜单中或点击“Android 更新”。）
> * 唯一按钮：`"Devam Et"`（继续）

![阶段 2 实景（本样本实采）：真机运行捕获冷启动全屏土耳其语诱导页，标题为 Android Güncelleme，要求点击 Devam Et 并在下一屏开启无障碍权限](../../../../assets/samples/android/8beae1f6b21c_raw_frame.png)

#### 阶段 3：系统无障碍页伪装条目与拒权死循环重弹及后台保活请求

* **行为序列与强迫交互**：
  1. 点击 `Devam Et` 后跳转至系统无障碍设置列表（`Accessibility` -> `DOWNLOADED APPS`），列表中显示伪装名 `ANDROID GUNCELLEME`（`Off`）；因 `res/xml/ykoojnc.xml` 刻意省略 `android:description`，进入服务详情页后显示 `No description provided.`，完全隐瞒窗口读取能力，页面底部仍悬浮提示 `Enable ANDROID GUNCELLEME`。
  2. 触发开启开关时，系统弹出高危权限警告框询问是否允许 `ANDROID GUNCELLEME` 完全控制设备（`Allow ANDROID GUNCELLEME to have full control of your device?`）。
  3. 在真机 UTG 实测中点击 `Deny` 拒绝授权后，应用在 `2.0s` 内强制重拉同一土耳其语诱导页（`RELAUNCHED_LURE_DIALOG`），随后在 `5.5s` 叠加弹出系统忽略电池优化请求（`Let app always run in background?`），并在 `10.5s` 再次拉回土耳其语 `Android Güncelleme` 引导页，通过反复重弹逼迫受害者最终点击允许。
* **真实诱骗原话 / 界面文案**：

> **【系统列表及设备管理器伪装服务名】**
> * `"ANDROID GUNCELLEME"`（土耳其语“ANDROID 更新”，由无障碍服务与设备管理器共同复用）

![阶段 3 实景（本样本实采）：真机 UTG 完整轨迹记录土耳其语诱导页、跳转无障碍列表 ANDROID GUNCELLEME、服务详情页无描述、点 Deny 后 2 秒重弹诱导页并穿插请求忽略电池优化的全过程](../../../../assets/samples/android/8beae1f6b21c_utg_storyboard.png)

#### 阶段 4：设备管理器锁机/擦除胁迫、银行密码框覆盖与短信 2FA 劫持

* **行为序列与强迫交互**：
  1. 获取无障碍权限后，服务 `fuacmnhqmbbj` 监听 `typeWindowContentChanged | typeWindowStateChanged` 并启用 `canRetrieveWindowContent="true"`，随后可利用无障碍自动点击激活声明 `<force-lock/>` 与 `<wipe-data/>` 策略的设备管理器接收器 `sozjrrawore`（`res/xml/hcvtxkwgwp.xml`），同时在用户尝试关闭无障碍或卸载应用时自动拦截并回退。
  2. 木马结合 `WebView.addJavascriptInterface` 注入针对土耳其及欧洲网银、加密货币交易所的伪造密码覆盖层窃取账号口令，并通过 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`android.app.role.SMS` 及 `WAP_PUSH_DELIVER` 组件拦截银行动态 OTP 验证码；必要时可触发远程强制锁屏（`force-lock`）或擦除数据（`wipe-data`）实施胁迫与毁证。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段加密 DEX 远端下发银行覆盖层的具体文本原话。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段壳反射篡改 `ClassLoader` 与动态加载**：
  * 主 `classes.dex`（`2,686,900` 字节）仅含一阶段壳与第三方 SDK（`com.amap`、`com.appsflyer`、`com.linecorp`、`jackson`），`com.qyqnmuqtrwcsxf.*` 全部隐藏在私有目录释放的二阶段 DEX 中。
  * 核心加载链为 `com.cave.series.DAqUrXn.attachBaseContext()` -> `privatepledge` / `sessionunlock` -> `walnutjoy` -> `com.cave.series.YWoWjQcQfIlXjPdByPs.digitalhabit()`；其中 `despairarmed` 异或解密出 `android.app.ActivityThread`，`wetwhen` 解出 `LoadedApk`，`phrasedecorate()` 使用 `Field.set` 替换 `ClassLoader`，`crashworry()` 反射构造 `DexClassLoader`。
* **双面命名对抗与 XML 特权配置**：
  * 应用 `android:label` 为纯空格隐身字符串，而无障碍服务与设备管理器 `android:label` 均硬编码为 `"ANDROID GUNCELLEME"`，且使用 `CN=Android Debug, O=Unknown` 默认调试私钥签名。
  * 无障碍配置（`res/xml/ykoojnc.xml`）与设备管理器配置（`res/xml/hcvtxkwgwp.xml`）实测如下：
    ```xml
    <!-- res/xml/ykoojnc.xml -->
    <accessibility-service
        android:accessibilityEventTypes="0x00000820"
        android:accessibilityFlags="0x00000013"
        android:canRetrieveWindowContent="true" />

    <!-- res/xml/hcvtxkwgwp.xml -->
    <device-admin>
      <uses-policies>
        <force-lock/>
        <wipe-data/>
      </uses-policies>
    </device-admin>
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部 URL（本篇基于 MalwareBazaar 真实样本静态逆向与本机真机动态 UTG 实测档案重构）。
* **真实下载样本**：
  * SHA-256：`8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_8beae1f6b21c_8beae1f6b21cec17eed82fb7af25e1782d5b7bf10fd22369603313f1b1a5e5e4.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_8beae1f6b21cec17.apk`
