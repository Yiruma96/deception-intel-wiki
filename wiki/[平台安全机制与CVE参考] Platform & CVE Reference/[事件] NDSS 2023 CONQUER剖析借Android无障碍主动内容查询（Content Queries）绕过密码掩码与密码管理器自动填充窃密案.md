# [事件] NDSS 2023 CONQUER剖析借Android无障碍主动内容查询（Content Queries）绕过密码掩码与密码管理器自动填充窃密案

* **攻击类型**：Android 无障碍权限滥用与侧信道口令窃取（Accessibility Service Content-Query Side Channel）
* **活跃时间与地区**：2023 年 2 月（NDSS Symposium 2023 披露，2023-02-27 至 2023-03-03）· 全球范围；影响 **Android 4.1 至 Android 12** 全版本系统内置密码输入框（并在 HarmonyOS 2.0.0 实机复现）。大规模静态扫描 AndroZoo **324,125** 款应用（成功分析 **324,080** 款）显示，在使用自定义密码框的 **13,786** 款应用中，**13,001** 款（**94.30%**）继承 `TextView` 且存在该侧信道缺陷（100% 可受攻击）；对 **20** 名受试者与 **108** 个 RockYou 真实口令的实证中，单次输入完整口令恢复成功率达 **60.18%–69.44%**（均值 **64.91%**），16 位密码平均查询耗时 **174 ms**。
* **涉事软件与样本**：
  * **受影响系统组件与测试目标**：Android 无障碍框架 `AccessibilityService`、`TextView` / `EditText` 密码控件；文中以 Bank of America（`com.infonow.bofa`，密码框含 `android:contentDescription="enter"`）与支付宝（`com.eg.android.AlipayGphone`，密码框视图 ID `com.ali.user.mobile.security.ui:id/content`，已通过重写 `AccessibilityDelegate.sendAccessibilityEvent()` 阻断被动无障碍事件）作为机制验证对象；另提及历史滥用无障碍的恶意软件家族 `Anubis`、`FluBot`。
  * **高危权限与核心接口**：`BIND_ACCESSIBILITY_SERVICE`（Android 无障碍服务权限）；滥用标准辅助 API `getRootInActiveWindow()`、`findAccessibilityNodeInfosByText(text)`、`findAccessibilityNodeInfosByViewId(id)` 及 `AccessibilityNodeInfo.getText().length()`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导授权 Android 无障碍服务权限

* **行为序列与强迫交互**：
  1. 恶意应用伪装为常见实用或辅助类软件诱导受害者安装并启用无障碍服务（`AccessibilityService`）。
  2. 系统在开启开关前弹出风险提示窗，但依据论文引用的大规模权限研究结论，用户为获取功能便利常忽略安全告警并直接确认授权。
  3. 即使受害者已将系统设置中的「显示密码（Make passwords visible）」关闭，且目标应用通过自定义 `AccessibilityDelegate` 禁用了密码输入事件的被动推送，攻击路径仍成立。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（论文在威胁模型中基于用户常为便利忽略系统无障碍告警的实证前提开展研究）。

---

#### 阶段 2：前台窗口探测与主动长度轮询（突破事件屏蔽）

* **行为序列与强迫交互**：
  1. 恶意后台服务通过无障碍框架监测前台窗口切换，识别受害者进入银行、支付或社交应用登录界面。
  2. 针对屏蔽被动无障碍事件的应用（如启用自定义 `AccessibilityDelegate` 拦截 `sendAccessibilityEvent()`），攻击面通过 `getRootInActiveWindow()` 与 `findAccessibilityNodeInfosByViewId()` 定位密码输入节点，并轮询 `getText().length()` 感知长度变化，从而确定输入或密码管理器自动填充的触发时机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程为后台静默感知，无前端诱导弹窗）。

---

#### 阶段 3：主动内容查询与混合侧信道口令还原（CONQUER）

* **行为序列与强迫交互**：
  1. **绕过掩码的内容查询侧信道**：尽管密码框在界面仅显示掩码圆点，系统 API `findAccessibilityNodeInfosByText(text)` 仍会在底层的原始文本与 `android:contentDescription` 属性中执行不区分大小写的包含匹配并返回匹配节点，实现盲猜验证。
  2. **延迟查询消歧（Lazy Query）**：为排除 `android:contentDescription`（如 `"enter"`）引起的匹配歧义，引擎记录匹配失败或歧义字符位置并推迟解析，直至出现不在描述文本中的字符后，再反向补全前序字符。
  3. **时间与状态机侧信道恢复大小写**：提取字母间的输入时间间隔（过滤标点/数字等键盘切换间隔后执行 z-score 标准化，采用 MOBIKEY 数据集标定阈值 `1.028`），结合包含 `Lowercase`、`Switching`（单次 Shift）与 `Uppercase`（Caps-Lock）的三态非确定有限自动机（NFA）及键盘切换状态分支机制还原大小写。
  4. **密码管理器自动填充窗口截获**：当受害者使用密码管理器自动填充后，若未在极短毫秒窗口内立即点击登录，主动内容查询仍可获取不区分大小写的口令内容（但因缺乏逐字敲击时间序列，无法直接利用时序侧信道恢复大小写）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（整个查询与推理在后台静默完成，20 名受试者均未察觉卡顿或界面异常）。

---

#### 阶段 4：登录提交确认与凭据外传

* **行为序列与强迫交互**：
  1. 监听到用户点击登录按钮（如通过常规辅助事件或节点状态变化确认输入结束）后，整合候选口令集并外传。
  2. 针对 RockYou 高频实测密码集的评估显示，基于单一敲击记录的一次性还原平均成功率达 **64.91%**（对纯小写、全大写或仅首字母大写的 3 类常见模式达 **100%**，覆盖 99.55% 的常见含字母口令结构），完成高隐蔽性凭据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **根因代码机制（Android 框架层 `findAccessibilityNodeInfosByTextUiThread`）**：
  * `findAccessibilityNodeInfosByText(text)` 经 IPC 转发至目标客户端视图后，在无自定义 `AccessibilityNodeProvider` 时调用 `root.findViewsWithText(...)` 并同时传入 `View.FIND_VIEWS_WITH_TEXT` 与 `View.FIND_VIEWS_WITH_CONTENT_DESCRIPTION` 标志位：
```java
// AOSP 客户端处理逻辑关键片段（论文 Listing 1）
AccessibilityNodeProvider provider = root.getAccessibilityNodeProvider();
if (provider != null) {
    infos = provider.findAccessibilityNodeInfosByText(text, virtualDescendantId);
} else if (virtualDescendantId == AccessibilityNodeProvider.HOST_VIEW_ID) {
    ArrayList<View> foundViews = mTempArrayList;
    foundViews.clear();
    root.findViewsWithText(foundViews, text,
        View.FIND_VIEWS_WITH_TEXT
        | View.FIND_VIEWS_WITH_CONTENT_DESCRIPTION
        | View.FIND_VIEWS_WITH_ACCESSIBILITY_NODE_PROVIDERS);
}
```
  * 基类 `View.findViewsWithText()` 仅检索 `contentDescription`，但 `TextView` 重写了 `findViewsWithText()` 以检索自身文本且未重写 `getAccessibilityNodeProvider()`，导致所有基于 `TextView` / `EditText` 的系统及自定义密码框暴露真实输入内容。
* **静态审计判定准则与端侧缓解**：
  * **漏洞识别条件**：自定义密码框（`android:inputType` 为密码类型）继承自 `TextView`，且其自身及父类（不含 `TextView`）既未重写 `findViewsWithText()`，也未通过重写 `getAccessibilityNodeProvider()` 提供安全的自定义 `AccessibilityNodeProvider`。
  * **防御建议与厂商响应**：应用层应采用自定义密码控件并重写上述两个接口屏蔽明文检索；系统层可在服务端拦截对密码节点的文本查询，但 Google 评估该能力为 TalkBack 等合法无障碍服务所必需且启用时已有用户告警，暂未于框架层移除该行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Do Not Give A Dog Bread Every Time He Wags His Tail: Stealing Passwords through Content Queries (CONQUER) Attack - NDSS 2023](https://www.ndss-symposium.org/wp-content/uploads/2023/02/ndss2023_f5_paper.pdf)
