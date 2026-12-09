# [sample] Asacub_com.amputate.volunteer_c0cfd462（19 KB 极简原生态 Asacub 银行木马：三处拉丁-西里尔同形字投毒与 10.5 秒清栈重跳自点击授权）

* **攻击类型**：移动银行木马 / 假系统故障恐吓 × 拉丁-西里尔同形字混淆 × 10.5 秒周期清栈强迫跳转与无障碍自点击授权 × 短信劫持
* **活跃时间与地区**：2018 年样本（收录于 `MalRadar_2014_2021` 数据集） · 俄罗斯及俄语区（全俄语界面与俄文确认词表） · 单包定性指标：`19,941` 字节（APK 总大小）、单一 `classes.dex`（`23,468` 字节）、4 节点/5 边真机 UTG 复现路径
* **涉事软件与样本**：伪装应用 `CMС - Сообщeние`（含拉丁同形字，意为「消息/短信」） · 伪装无障碍服务 `Основнoй процесс`（含拉丁同形字，意为「主进程」） · 包名 `com.amputate.volunteer` · 恶意家族 `Asacub` · 无障碍服务类 `com.amputate.volunteer.BaseballSentiment` · 设备管理器 `DishPump` · 核心 C2 URL `http://gonoprome[.]com/fv5sc5g9oz2dl04u/index[.]php` · 高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`RECEIVE_BOOT_COMPLETED` 等 · SHA-256 `c0cfd462ab21f6798e962515ac0c15a92036edd3e2e63639263bf2fd2a10c184` · 本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Asacub_c0cfd462ab21f679.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动后台常驻循环与假系统组件伪装

* **行为序列与强迫交互**：
  1. 受害者安装并触发该伪装为俄语系统短信组件 `CMС - Сообщeние` 的 19 KB 极简木马后，`Application` 类 `com.amputate.volunteer.PromoteHair.onCreate` 立即启动前台常驻服务 `Demonstrator`（调用 `startForeground(1609, ...)` 创建不可清除的常驻通知，通知渠道 `com.amputate.volunteer.SUIT`，名称 `Echo`）。
  2. 同时建立名为 `"Possibility"` 的 `HandlerThread`，通过 `PromoteHair.c()` 以 `postDelayed(1098ms)` 每约 1.1 秒轮询一次 `c.b` → `c.f`，读取 `Settings.Secure.enabled_accessibility_services` 检查是否包含 `"com.amputate.volunteer"`。
  3. 首次循环时静态时间基准 `a` 为 `0`，条件 `j - a > 10453` 必然成立，立即触发引导跳转逻辑；同时在桌面名、服务名与提示文本三处混入拉丁字符（`C`/`e`/`a`/`o`）替换西里尔字母，对抗纯俄语关键词匹配。
* **真实诱骗原话 / 界面文案**：

> **【系统桌面与无障碍服务伪装名称（含拉丁同形字）】**
> * 桌面应用名称：`"CMС - Сообщeние"`（首字母 `C`、词中 `e` 为拉丁字母，视觉仿冒西里尔文「SMS - 消息」）
> * 无障碍服务标签与通知标题：`"Основнoй процесс"`（词中 `o` 为拉丁字母，意为「主进程」）

#### 阶段 2：假系统故障 Toast 恐吓与 10.453 秒清栈强制重跳循环

* **行为序列与强迫交互**：
  1. 检测到未授予无障碍权限时，`c.c(Context, long)` 以 `10453ms`（约 10.5 秒）为冷却阈值，携带 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TASK` 强行拉起透明无历史记录 Activity `com.amputate.volunteer.Nail`（主题 `Theme.Translucent.NoTitleBar`，配置 `noHistory`）。
  2. `Nail.onCreate()` 首行即弹出原生 `Toast` 假称系统运行异常，要求为「主进程」开启统计访问权限，紧接着执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 直跳系统无障碍设置页并立即 `finish()`，全程不提供任何取消、跳过或稍后按钮。
  3. 前台常驻通知 `Demonstrator.a()` 持续在通知栏展示完全相同的恐吓文案；若受害者从设置页返回或拒绝开启，`HandlerThread` 在约 10.5 秒后再次清栈重拉 `Nail` 并重复跳转，形成死循环逼迫。
* **真实诱骗原话 / 界面文案**：

> **【假系统故障恐吓 Toast 与常驻通知原文（`Nail.onCreate` / `Demonstrator.a`）】**
> * `"Сиcтeмa нe коррeктнo рaботаeт, вaм необхoдимo включить дoступ к cтатиcтикe для 'Основнoй процесс'"`（系统运行不正确，您需要为“Основнoй процесс”开启统计访问权限。——其中 `c`/`e`/`a`/`o` 均混用拉丁同形字）

#### 阶段 3：系统设置页无障碍自动点击授权与多权限串联劫持

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表中，`BaseballSentiment` 仅显示无说明标签 `"Основнoй процесс"`（未配置 `android:description`），受害者开启开关瞬间，服务通过 `onAccessibilityEvent` 立即接管界面。
  2. 一旦监听到 `com.android.settings` 窗口内容或状态变化事件，`BaseballSentiment.a(AccessibilityNodeInfo)` 遍历界面节点，命中系统确认按钮资源 ID（`com.android.settings:id/right_button`、`button1`、`restricted_action`、`action_button`）或俄语确认关键词即自动调用 `performAction(16)`（`ACTION_CLICK`）代替用户完成二次弹窗确认，随即置标志位并调用 `performGlobalAction(2)`（`GLOBAL_ACTION_BACK`）退出设置页隐藏痕迹。
  3. 同一后台轮询循环还串联拉起 `ACTION_CHANGE_DEFAULT`（强求接管默认短信应用）以及 `DishPump` 设备管理器激活页面（`ADD_EXPLANATION` 传空字符串），实现高危权限批量收割；若用户尝试撤销无障碍权限，后台循环将立即重新触发阶段 2 引导链。
* **真实诱骗原话 / 界面文案**：

> **【自动点击系统确认弹窗匹配的俄语按钮词表（`BaseballSentiment`）】**
> * `"да"`（是） / `"ок"`（确定） / `"подтвердить"`（确认） / `"разрешить"`（允许） / `"отправить"`（发送） / `"активировать"`（激活）

#### 阶段 4：短信拦截外传与 C2 回连窃密

* **行为序列与强迫交互**：
  1. 获权并接管默认短信与设备管理后，木马利用 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE` 与 `READ_CONTACTS` 权限窃取受害者短信验证码、联系人列表及通话能力。
  2. 唯一明文外联 C2 端点为 `http://gonoprome[.]com/fv5sc5g9oz2dl04u/index[.]php`，用于上报设备信息及回传拦截的敏感通信数据；本地 APK 包内不含 `assets/`、HTML 登录页或覆盖层页面资源（全包为 23 KB 纯代码 DEX），真实钓鱼界面或进一步指令依赖动态运行期/远端下发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简单 DEX 与纯原生无资产结构**：
  * 整个 APK 仅 `19,941` 字节（9 个 ZIP 条目：`AndroidManifest.xml` 10,264 字节、单一 `classes.dex` 23,468 字节、`res/xml/jaoyiydjf.xml`、`res/xml/ycnwlk.xml` 等），无 `assets/` 目录、无 `.so` 原生库、无加壳保护，引导与自点击逻辑全部明文存在于 `classes.dex` 中。
* **无障碍配置与自动点击核心锚点**：
  * 无障碍服务清单声明：`com.amputate.volunteer.BaseballSentiment`（关联 `res/xml/jaoyiydjf.xml`），设置 `canRetrieveWindowContent="true"`、`flagReportViewIds`，未声明 `android:description`；`canPerformGestures="false"`、`isAccessibilityTool="false"`（`targetSdk=27`），监听范围全局通配未限定 `packageNames`。
  * 自动点击确认节点筛选逻辑（`BaseballSentiment.onAccessibilityEvent` / `a(AccessibilityNodeInfo)`）：
    * 匹配按钮 ID：`com.android.settings:id/right_button`、`com.android.settings:id/button1`、`com.android.settings:id/restricted_action`、`com.android.settings:id/action_button`。
    * 匹配俄文按钮文本：`["да", "ок", "подтвердить", "разрешить", "отправить", "активировать"]`，命中后调用 `performAction(16)` 并随后调用 `performGlobalAction(2)` 回退。
* **周期清栈重跳与同形字对抗锚点**：
  * `com.amputate.volunteer.PromoteHair.onCreate` / `$1.run`：创建 `HandlerThread("Possibility")` 并以 `postDelayed(1098ms)` 循环调用 `c.b` → `c.f` 读取 `Settings.Secure.enabled_accessibility_services`。
  * `com.amputate.volunteer.c.c(Context, long)`：以 `10453ms` 阈值带 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TASK` 启动透明 Activity `Nail`。
  * `com.amputate.volunteer.Nail.onCreate`：弹 Toast 随即拉起 `android.settings.ACCESSIBILITY_SETTINGS` 并 `finish()`。
  * 三处同形字混淆文本：`CMС - Сообщeние`、`Основнoй процесс`、`Сиcтeмa нe коррeктнo рaботаeт, вaм необхoдимo включить дoступ к cтатиcтикe для 'Основнoй процесс'`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The rise of mobile banker Asacub (Securelist)](https://securelist.com/the-rise-of-mobile-banker-asacub/87591/)（家族背景与归类来源，本案具体静态行为均来自本地实体 APK 逆向实测）
* **真实下载样本**：
  * SHA-256：`c0cfd462ab21f6798e962515ac0c15a92036edd3e2e63639263bf2fd2a10c184`
  * 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Asacub_c0cfd462ab21f679.apk`
  * 关联本地分析文件：[Asacub__c0cfd462ab.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__c0cfd462ab.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Asacub__c0cfd462ab/静态审计报告.md)
