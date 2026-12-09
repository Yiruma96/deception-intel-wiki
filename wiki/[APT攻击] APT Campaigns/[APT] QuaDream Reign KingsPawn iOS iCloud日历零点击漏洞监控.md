# [APT] QuaDream Reign KingsPawn iOS iCloud日历零点击漏洞监控

* **攻击类型**：商业雇佣兵间谍软件（Mercenary Spyware） · iCloud 日历零点击漏洞利用（`ENDOFDAYS`）与全功能持久化端侧监控
* **活跃时间与地区**：2019 年 – 2023 年初（`ENDOFDAYS` 零点击日历事件观测窗口为 2021 年 1 月至 2021 年 11 月；2021 年 11 月 23 日苹果向受影响用户发出威胁通知；2021 年底至 2023 年初测绘发现活跃基础设施） · 受害者分布于北美、中亚、东南亚、欧洲及中东地区（涵盖记者、政治反对派人士与非政府组织工作者）；服务端运行节点定位至保加利亚、捷克、匈牙利、加纳、以色列、墨西哥、罗马尼亚、新加坡、阿联酋（UAE）及乌兹别克斯坦（另有报道指向沙特阿拉伯采购及向印度尼西亚、摩洛哥推销） · 至少确认 5 名公民社会受害者（其中 2 起为高置信度、3 起为中置信度），互联网测绘识别出超过 600 台关联服务器与 200 个域名；Meta 于 2022 年 12 月报告披露约 250 个疑似用于测试 QuaDream iOS/Android 间谍软件的账号；塞浦路斯法院文件另披露其境外分销商 InReach 自 2019 年 6 月起未按 92% 比例结算的销售欠款达 6,079,814 美元
* **涉事软件与样本**：以色列商业监控厂商 **QuaDream Ltd**（קוודרים בע"מ，主要关联人员含 Ilan Dabelstein、Guy Geva、Nimrod Rinsky、Avi Rabinowitz/Rabinovitch、Zvi Fischler 及法律顾问 Vibeke Dank）及其塞浦路斯境外代理/联合体 **InReach**（由 Cycotech Ltd / Roy Glasberg Keller 全资控股，创始人 Doron Breiter、Christos Shiakallis、Nenad Grozdanic）；商业间谍软件 **Reign**，微软威胁情报（Microsoft Threat Intelligence）将其 iOS 二进制样本命名为 **KingsPawn**（包括初始下载器 `Sample 1` 与全功能主载荷 `Sample 2`）；疑似 iOS 14 零点击漏洞 **ENDOFDAYS**（实证攻破 `iOS 14.4` 与 `iOS 14.4.2`）；伪装运行路径 `/private/var/db/com.apple.xpc.roleaccountd.staging/subridged` 与临时子目录 `/private/var/db/com.apple.xpc.roleaccountd.staging/PlugIns/fud.appex/`；恶意 `.ics` 固定事件摘要 `"Meeting"` 与描述 `"Notes"`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造回溯日期的恶意 iCloud 日历邀请并投递

* **行为序列与强迫交互**：
  1. 在 2021 年 1 月至 11 月期间，使用 QuaDream 监控系统的操作方通过专用 `@icloud.com` 账号（报告脱敏记为 `[REDACTED1]@icloud.com`、`[REDACTED2]@icloud.com`），向目标受害者的 Apple ID 发送特制 iCloud 日历邀请（`.ics` 文件）。
  2. 恶意 `.ics` 文件具有高度固定的特征：包含**两个时间相互重叠且日期被回溯至过去**的日历事件，事件摘要（`SUMMARY`）统一设为 `"Meeting"`，事件描述（`DESCRIPTION`）统一设为 `"Notes"`。
  3. 攻击者在 `.ics` 文件键值中嵌入了闭合与开启的 `]]>` 与 `<![CDATA[` 标签（形成 XML 转义/注入结构），且 `SEQUENCE` 与 `LAST-MODIFIED` 字段表明该日历文件曾被二次更新触发重同步。
  4. 除零点击日历路径外，Citizen Lab 在网络测绘中还识别出部分用于支撑 QuaDream 单点击（one-click）浏览器漏洞利用的服务器；另有 1 起定制化感染案件显示，目标设备的 `duetexpertd` 进程曾被诱导启动 WebKit 实例并跳转至恶意 URL。
* **真实诱骗原话 / 界面文案**：

> **【恶意 iCloud 日历邀请固定字段（零点击载荷载体，非交互提示文案）】**
> * 日程摘要（`SUMMARY`）：`"Meeting"`（直译：“会议”）
> * 日程描述（`DESCRIPTION`）：`"Notes"`（直译：“笔记”）

#### 阶段 2：后台静默同步与零点击漏洞触发（`ENDOFDAYS`）

* **行为序列与强迫交互**：
  1. 当目标 iPhone 收到 iCloud 日历邀请后，苹果推送通知服务（APNs）自动向设备下发主题为 `com.me.cal`、携带用户目录服务标识符（DSID）的推送消息。
  2. 该推送消息被路由至系统进程 `dataaccessd`，驱动其自动与 iCloud 日历服务器执行 WebDAV 同步（RFC 6578）获取新日程 URL，并随后发送 `CALDAV:calendar-multiget REPORT`（RFC 4791）请求拉取完整日程。
  3. 服务器返回的 XML 响应将每个 `.ics` 文件包裹在 `<calendar-data>` 的 `CDATA` 区块内；由于 `.ics` 中包含人为构造的 `]]>` 与 `<![CDATA[` 标签，疑似在客户端解析 XML 响应时注入额外 XML 数据从而触发 `ENDOFDAYS` 漏洞。
  4. 在 iOS 14（包括当时的最新版 `iOS 14.4` 与 `iOS 14.4.2`）上，任何时间被回溯至过去日期的 iCloud 日历邀请都会被系统自动静默处理并直接写入用户日历，**全程不会弹出任何面向用户的提示或通知**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗话术（利用 iOS 14 对过去日期日历邀请无弹窗静默入库的特性实现零点击触发）。

#### 阶段 3：分级加载 `KingsPawn` 载荷与伪装进程驻留

* **行为序列与强迫交互**：
  1. 前期漏洞利用链生成并向后续阶段传递一段包含 40 个 iOS 内核结构内存偏移量的特定 JSON 编码数据。
  2. 初始下载器（`Sample 1`，内含多处可关联至 QuaDream 的字符串引用）首先在终端采集基础设备信息并外传，随后下载并执行全功能最终载荷（`Sample 2`）。
  3. 两阶段载荷使用几乎完全一致的进程派生函数，在 `/private/var/db/com.apple.xpc.roleaccountd.staging/` 下创建并随后清除子目录 `PlugIns/fud.appex/`。
  4. 主间谍软件以 XOR 混淆字符串硬编码释放路径 `/private/var/db/com.apple.xpc.roleaccountd.staging/subridged`。尽管 `subridged` 是 iOS 合法系统进程名称，但正常情况下绝不会从 `com.apple.xpc.roleaccountd.staging` 目录启动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全功能窃密、未来日期 TOTP 劫持与 `CCF1`/`CCF2` 自毁擦除

* **行为序列与强迫交互**：
  1. 最终载荷 `Sample 2` 全面接管终端隐私与硬件能力，支持：通话录音、麦克风环境窃听、调用前后置摄像头拍照、读取并移除设备钥匙串（Keychain）凭据、实时定位追踪、在本地 SQL 数据库执行查询，以及按特征检索和操作本地文件系统。
  2. 为实现对云端数据的持久化直连窃取，木马劫持系统 `Anisette` 框架并 Hook `gettimeofday` 系统调用，从而生成任意未来日期有效的 iCloud 基于时间的一次性双因素认证密码（TOTP）。
  3. 窃取数据经 HTTPS POST 回传至由超过 600 台服务器与 200 个域名组成的后台网络（部分使用自定义根证书及返回自签名 Kubernetes 证书）。
  4. 收到 C2 下发的包含特定邮箱地址的清理指令后，样本执行自毁及痕量擦除：分别删除 `locationd/clients.plist` 中的 `subridged` 记录、清除 `com.apple.identityservices.idstatuscache.plist` 中攻击者 iCloud 邮箱缓存，并运行 `CCF1`（EventKit 枚举清理）与 `CCF2`（直接操作 `Calendar.sqlitedb` 删除参与者与变更记录并执行 `VACUUM`）抹除日历漏洞残留；但在部分设备上仍遗留被研究者称为 `Ectoplasm Factor` 的隐蔽取证痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **进程伪装路径与子目录派生**：
  * `Sample 1` 与 `Sample 2` 共用相同的进程派生逻辑，创建并随后清理以下目录：
    ```text
    /private/var/db/com.apple.xpc.roleaccountd.staging/PlugIns/fud.appex/
    ```
  * `Sample 2` 以 XOR 混淆硬编码主载荷执行路径为 `/private/var/db/com.apple.xpc.roleaccountd.staging/subridged`，借用合法系统进程名 `subridged` 混杂运行上下文；两者均解析同一套由前序漏洞链传递的 40 个 iOS 内核结构内存偏移量 JSON 编码。
* **`.ics` 恶意载荷与 CalDAV XML CDATA 逃逸注入特征**：
  * 受害者 iCloud 日历中提取的 `.ics` 文件在关键字段内嵌 `]]>` 与 `<![CDATA[` 标签：
    ```text
    DESCRIPTION
    ]]>
    :x
    ATTENDEE;EMAIL=[redacted victim]...
    ATTENDEE
    <![CDATA[
    :Notes
    ```
  * 对应 `dataaccessd` 向 iCloud 发起 `CALDAV:calendar-multiget REPORT`（RFC 4791）时服务端返回的 XML 封装结构：
    ```xml
    <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
    <multistatus xmlns="DAV:">
    <response xmlns="DAV:">
      <href>/path/to/event.ics</href>
        <propstat>
          <prop>
            <getetag xmlns="DAV:">"..."</getetag>
            <calendar-data xmlns="urn:ietf:params:xml:ns:caldav">
              <![CDATA[BEGIN:VCALENDAR
              ...
    ```
  * 取证检索 `Calendar.sqlitedb` 中 `ENDOFDAYS` 攻击事件的 SQL 特征签名：
    ```sql
    SELECT * FROM calendaritem WHERE summary="Meeting" AND description="Notes";
    ```
* **iCloud 持久化认证劫持**：通过劫持 `Anisette` 框架并 Hook `gettimeofday` 系统调用伪造未来时间戳，生成可长期使用的 iCloud TOTP 验证码。
* **反取证自毁与双轨日历清理函数（`CCF1` / `CCF2`）**：
  * 删除 `/private/var/root/Library/Caches/locationd/clients.plist` 中以 `"subridged"` 结尾的记录，并从 `/private/var/mobile/Library/Preferences/com.apple.identityservices.idstatuscache.plist`（适用于 iOS 14.6 及更早版本）清除指定攻击者邮箱。
  * **`CCF1`**：调用 EventKit 枚举过去 728 天内所有日程，若组织者邮箱匹配 C2 指定邮箱，则调用 `-[EKEventStore removeEvent:span:commit:error:]` 删除事件。
  * **`CCF2`**：直接以共享缓存及 WAL 日志模式打开 `/var/mobile/Library/Calendar/Calendar.sqlitedb`：
    ```text
    file:%s?cache=shared&mode=rwc&_journal_mode=WAL&_timeout=10000
    ```
    检索目标邮箱后执行批量清理与数据库压缩截断：
    ```sql
    SELECT DISTINCT identity_id FROM Participant WHERE email = "%s"
    DELETE FROM Identity WHERE ROWID = %d;
    DELETE FROM CalendarItemChanges WHERE record IN ( SELECT owner_id FROM ParticipantChanges WHERE email = "%[2]s" );
    DELETE FROM ParticipantChanges WHERE email = "%[2]s";
    VACUUM;
    PRAGMA wal_checkpoint(TRUNCATE);
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Citizen Lab: QuaDream Exploits, Victims & Customers](https://citizenlab.ca/research/spyware-vendor-quadream-exploits-victims-customers)
