# [sample] Chameleon 家族 `com.stub` 伪装 Employee CRM 员工登录加载器（`b8ea7490`）

* **攻击类型**：高危权限诱导 / 银行木马前置投递壳（Android 伪装企业 CRM 应用、WebView 钓鱼登录页与敏感安装权限诱导）
* **活跃时间与地区**：2024 年 9 月 27 日 19:22:43（MalwareBazaar 首次捕获）· 地区及感染量未披露（界面为英文 `Employee CRM` 员工登录页，诱骗关键词含 `accessibility`、`install`、`chrome`）
* **涉事软件与样本**：
  * **伪装应用 / 平台**：`Employee CRM`（样本文件名 `Employee CRM.apk`，大小 `3,162,578` 字节）
  * **包名与组件**：`com.stub`（主活动 `com.stub.webview.MainActivity`）
  * **恶意家族**：`Chameleon`（标签：`Android, apk, banking, Chameleon, dropper, signed`）
  * **涉诈 / 外联域名**：`https://crmlogin.info`
  * **声明高危权限与系统组件**：`android.permission.REQUEST_INSTALL_PACKAGES`、静态字节命中 `AccessibilityService`（注：清单拓扑中无独立声明的无障碍 XML 配置文件，主活动内含 `WebView` 登录资产 `assets/iluqsryxvf.html`）
  * **SHA-256 哈希**：`b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Chameleon_b8ea74902684_b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Chameleon_b8ea74902684dcce.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：侧载投递与企业应用伪装

* **行为序列与强迫交互**：
  1. 攻击者将样本打包为 `Employee CRM.apk`（`3,162,578` 字节，已签名、`minSdk=24` / `targetSdk=31`），以企业员工客户关系管理系统客户端名义诱导目标侧载安装。
  2. APK 内部结构极度精简，仅包含 1 个 `classes.dex`（`10,396` 字节）与 17 个归档条目，充当轻量级存根与 WebView 投递壳，而非完整功能的原生客户端。
* **真实诱骗原话 / 界面文案**：原文未披露安装前分发渠道的具体引流话术，安装包桌面显示名称为「`Employee CRM`」。

#### 阶段 2：冷启动加载伪造 CRM WebView 登录页

* **行为序列与强迫交互**：
  1. 受害者打开应用后，唯一主活动 `com.stub.webview.MainActivity` 直接加载内置本地网页资产 `assets/iluqsryxvf.html`（或配合远端域名 `https://crmlogin.info`），在全屏 `WebView` 中渲染伪造的员工登录门户。
  2. 真机动态运行（UTG 实测 8 帧）显示，页面首先展示标题「`Hey, Login Now`」，提供「`Employee ID`」文本输入框、蓝色「`Next`」提交按钮以及底部「`Forgot password?`」链接。
  3. 用户聚焦输入框后弹出系统软键盘；填入员工编号（测试中输入占位值 `EMP1001`）并点击「`Next`」后，页面静态跳转至 `MyJavaScriptInterface` 桥接界面（显示蓝色多人/群组图标，帧头标注 `Document`），随后循环返回「`Hey, Login Now`」登录页等待凭据提交。
* **真实诱骗原话 / 界面文案**：

> **【WebView 伪造员工登录界面文案（实拍画面与包内资产实提）】**
> * 界面标题：`"Hey, Login Now"`（嘿，立即登录）
> * 输入框占位符：`"Employee ID"`（员工编号）
> * 提交按钮：`"Next"`（下一步）
> * 辅助链接：`"Forgot password?"`（忘记密码？）

![阶段 2 实景（本机实拍）：`Chameleon` `b8ea7490` 真机 UTG 8 帧流转实景，展示 `MainActivity` 加载假冒 `Employee CRM` WebView 登录页（`Hey, Login Now`、`Employee ID`、`Next`、`Forgot password?`）及提交后跳转至 `MyJavaScriptInterface` 蓝色群组图标页并循环返回登录页](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 3：后续安装权限与高危组件意图（静态特征边界）

* **行为序列与强迫交互**：
  1. 在本次真机 UTG 自动化跑测中，由于缺少真实有效的远端员工凭据或服务端校验未放行，应用仅停留在假 CRM 登录与 `MyJavaScriptInterface` 循环交互界面，未触发后续系统权限弹窗或无障碍设置跳转。
  2. 从 APK 静态结构可见其申请了 `android.permission.REQUEST_INSTALL_PACKAGES`（请求安装未知应用权限），且包内诱骗关键词命中 `accessibility`、`install`、`chrome`（静态字节同时命中 `AccessibilityService` 及外联地址 `https://crmlogin.info`），具备在后续流程中通过 WebView JS 桥诱导更新/安装二阶段恶意载荷并索取无障碍服务的典型投递器结构特征。
* **真实诱骗原话 / 界面文案**：原文及本次动态实测未观测到本阶段具体弹窗话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简存根壳架构**：APK 仅含 17 个文件条目，核心逻辑位于单个 `10,396` 字节的 `classes.dex` 中；Manifest 仅声明 1 个 Activity（`com.stub.webview.MainActivity`），未声明任何 Service 及无障碍 XML 配置文件（`res/xml`）。
* **WebView 载荷与 JS 桥接**：包内嵌入 `assets/iluqsryxvf.html`，`MainActivity` 通过 `MyJavaScriptInterface` 暴露给前端页面调用；静态字符串命中 `password`、`login`、`webview`、`accessibility`、`install`、`chrome` 以及外部业务/C2 域名 `https://crmlogin.info`。
* **权限面**：Manifest 声明高危安装权限 `android.permission.REQUEST_INSTALL_PACKAGES`（整包静态共检出 2 项权限声明，无商用加固壳）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（`b8ea74902684`）](https://bazaar.abuse.ch/sample/b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451)
  * [样本外联域名记录（`crmlogin.info`）](https://crmlogin.info)
* **真实下载样本**：
  * MalwareBazaar：[`b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451`](https://bazaar.abuse.ch/sample/b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451)
  * SHA-256：`b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Chameleon_b8ea74902684_b8ea74902684dcced62a5ca2c1d6932659decfefcbdb2615bfe5899e05eb1451.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Chameleon_b8ea74902684dcce.apk`
