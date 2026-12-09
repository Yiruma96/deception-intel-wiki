# [sample] Android_Cerberus_FlashPlayer_10Perms_NoDisplayAOSP_728a6ea4（Cerberus 假 Flash Player 实样：泄露 AOSP 密钥、隐身 NoDisplay Activity 与加密二阶段载荷）

* **攻击类型**：其他用户行为诱骗 · Android 银行木马与加密加载器（过时软件 `Flash Player` 品牌冒用 + 泄露 AOSP 测试密钥签名 + `Theme.NoDisplay` 空标题隐身 Activity + 无描述无障碍服务与加密二阶段载荷）
* **活跃时间与地区**：2019 年样本（MalRadar 2014–2021 收录，本机静态逆向分析）· 具体目标国家、感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `Flash Player`（无障碍服务名 `Flash Player Service`，设备管理器伪装名 `System Driver`，包名 `com.uxlgtsvfdc.zipvwntdy`，`targetSdk=27`）；恶意家族 `Cerberus`；入口类 `com.uxlgtsvfdc.zipvwntdy.ZCQefkpkSqO`；Application 壳类 `com.eramtetinr.gcsehxroyn.SHfnEU`；无障碍服务类 `com.uxlgtsvfdc.zipvwntdy.zksemxfl.RAKGxUYWGpo`（配置 `res/xml/vmwbef.xml`）；设备管理器接收器 `com.uxlgtsvfdc.zipvwntdy.nmhzcosgyedf.yaMEmAPT`（绑定 `@xml/uvu`）；隐身跳板 Activity `ybcdvfwxpn.GrlQupux`、`ybcdvfwxpn.uYnhSVcns`、`dvbTumHTyOA`；加密二阶段载荷 `unknown/support/resources.lz`（258,236 字节，文件头 `2bfc0000`）、`unknown/support/jkvzdnuoq`（601,998 字节高熵密文）与索引 `unknown/support/cache.txt`；泄露 AOSP 测试证书 `Email=android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View, ST=California, C=US`（`META-INF/CERT.RSA`）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；SHA-256 `728a6ea44aab94a2d0ebbccbf0c1b4a93fbd9efa8813c19a88d368d6a46b4f4f`（本地样本总库路径：[Cerberus_728a6ea44aab94a2.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_728a6ea44aab94a2.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：过时品牌冒用与泄露 AOSP 证书包装

* **行为序列与强迫交互**：
  1. 攻击者将桌面应用名设为已淘汰但仍在社工下载场景中常见的高频诱饵名 `Flash Player`，配合随机包名 `com.uxlgtsvfdc.zipvwntdy` 与 `targetSdk=27`，并使用公开泄露的 AOSP 测试公钥证书（`android@android.com`）签名发布。
  2. 清单内将无障碍服务命名为 `Flash Player Service`、将设备管理器接收器命名为 `System Driver`，同时故意省略无障碍服务的 `android:description`，确保系统设置列表不泄露任何读取屏幕的真实用途。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器应用伪装名称（`AndroidManifest.xml` `<application android:label>`）】**
> * `"Flash Player"`（Flash 播放器）

#### 阶段 2：冷启动壳解密与加密二阶段载荷调度

* **行为序列与强迫交互**：
  1. 受害者点击桌面 `Flash Player` 图标启动唯一入口 `ZCQefkpkSqO` 时，进程先无条件执行 `com.eramtetinr.gcsehxroyn.SHfnEU.onCreate()`。
  2. 明文 DEX 仅充当混淆壳与解密调度器（包含 `TSgtmhIs.qaiNbK` 解密链及无意义混淆占位串 `"tmtvul kmealsp"` 等），负责索引并解开 `unknown/support/resources.lz` 与 `unknown/support/jkvzdnuoq` 中的加密二阶段载荷；全部引导弹窗、WebView 教学页与跳转指令均藏于密文载荷内，不在明文 DEX 暴露。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（引导弹窗与教学文案位于 `unknown/support/resources.lz` 与 `unknown/support/jkvzdnuoq` 密文中，静态不可见）。

#### 阶段 3：隐身 `NoDisplay` 跳板与无说明无障碍授权

* **行为序列与强迫交互**：
  1. Manifest 中预置多个 `android:label=""` 并带有 `excludeFromRecents`、`noHistory` 与 `Theme.NoDisplay` 属性的隐身 Activity（`ybcdvfwxpn.GrlQupux`、`ybcdvfwxpn.uYnhSVcns`、`dvbTumHTyOA`），用于在切页或返回最近任务时隐藏自身痕迹。
  2. 解密载荷拉起系统无障碍设置页后，受害者在列表中仅能看到名为 `Flash Player Service` 的条目；因无 `android:description` 说明且 `targetSdk=27` 处于低版本权限模型下，用户难以察觉其全局读屏风险。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称（`AndroidManifest.xml` `<service android:label>`）】**
> * `"Flash Player Service"`（Flash 播放器服务；无任何用途说明文本）

#### 阶段 4：设备管理器防卸载锁定与全窗口窃密

* **行为序列与强迫交互**：
  1. 受害者开启无障碍服务后，`com.uxlgtsvfdc.zipvwntdy.zksemxfl.RAKGxUYWGpo` 绑定 `res/xml/vmwbef.xml`（启用 `canRetrieveWindowContent="true"`、`flagIncludeNotImportantViews` 与 `flagReportViewIds`），持续监听 `typeWindowContentChanged|typeWindowStateChanged` 事件，以全局通配模式抓取前台界面窗口内容与控件 ID，并配套多个后台辅助 Service（`HJGykA`、`MUSPcOURejIN`、`vOxlPEKl`、`HBOxMrf`、`QbhgNqIB`、`kjqHTlQgl`）协同运行。
  2. 同时，设备管理器接收器 `nmhzcosgyedf.yaMEmAPT` 伪装为系统驱动 `System Driver`（绑定 `@xml/uvu` 并高优先级监听 `DEVICE_ADMIN_DISABLED` / `ACTION_DEVICE_ADMIN_DISABLE_REQUESTED`），提高受害者停用或卸载恶意软件的阻力，配合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS` 与 `CALL_PHONE` 权限实施银行凭证窃取与短信拦截。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器伪装组件名称（`AndroidManifest.xml` `<receiver android:label>`）】**
> * `"System Driver"`（系统驱动）

---

### 真实样本静态逆向与代码对抗特征

* **明文空壳与外部加密资源载荷**：
  * APK 仅含 1 个未商业加壳的明文 `classes.dex`（`742,884` 字节），明文层仅包含字符串解密与混淆空壳分支（`SHfnEU.onCreate` 内 `TRwVWPI()` 与 `KWbjUpDysNY()` 为空实现，`switch` 分支恒不成立，仅保留 `"tmtvul kmealsp"`、`"cmieoncei chaj"` 等占位串）。
  * 全包明文 DEX 对 `ACCESSIBILITY_SETTINGS`、`APPLICATION_DETAILS_SETTINGS`、`android.settings`、`DexClassLoader` 与 `getAssets` 均零命中；真实业务逻辑与 UI 资源封装于 `unknown/support/resources.lz`（`258,236` 字节，头部 `2bfc0000`）与 `unknown/support/jkvzdnuoq`（`601,998` 字节高熵密文），由 `unknown/support/cache.txt` 索引（同批次另有等长随机串混淆文件）。
* **隐身 Activity 与无障碍能力位**：
  * 声明 `ybcdvfwxpn.GrlQupux`、`ybcdvfwxpn.uYnhSVcns`、`dvbTumHTyOA` 等多枚 `android:label=""`、`excludeFromRecents="true"`、`noHistory="true"`、`Theme.NoDisplay` 的隐藏组件。
  * 无障碍服务 `zksemxfl.RAKGxUYWGpo` 读取 `res/xml/vmwbef.xml`：`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，未限定 `packageNames`，开启 `flagIncludeNotImportantViews|flagReportViewIds`。
* **防卸载与敏感权限组合**：同时声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`（`@xml/uvu`）、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；同证书同期变体（`ffa5ac34`）亦采用相同 `support/*` 加密载荷壳架构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric — Cerberus: A New Banking Trojan from the Underworld（关联情报源标识）](https://www.threatfabric.com/blogs/cerberus-a-new-banking-trojan-from-the-underworld.html)
* **真实下载样本**：
  * `Cerberus` APK（SHA-256：`728a6ea44aab94a2d0ebbccbf0c1b4a93fbd9efa8813c19a88d368d6a46b4f4f`）：
    * 样本总库归档：[Cerberus_728a6ea44aab94a2.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_728a6ea44aab94a2.apk)
    * 原始样本文件：[Cerberus__728a6ea44a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__728a6ea44a.apk)
    * 本地静态审计档案：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Cerberus__728a6ea44a/静态审计报告.md)
