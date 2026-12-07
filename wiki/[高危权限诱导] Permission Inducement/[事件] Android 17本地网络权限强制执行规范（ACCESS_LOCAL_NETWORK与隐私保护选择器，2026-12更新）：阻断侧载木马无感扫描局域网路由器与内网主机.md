# [事件] Android 17本地网络权限强制执行规范（ACCESS_LOCAL_NETWORK与隐私保护选择器，2026-12更新）：阻断侧载木马无感扫描局域网路由器与内网主机

- **追踪批次**：`Hop-155A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年12月更新的Android本地网络权限指南明确Android 17（API 37）强制实施本地网络保护，要求应用优先采用免权限隐私选择器或显式申请ACCESS_LOCAL_NETWORK运行时权限（并规范撤权重置计数与NEARBY_WIFI_DEVICES映射），封堵恶意软件借家庭/企业Wi-Fi横向探测内网设备。

## 1. 机制与诱骗面综述

Android Developers官方《本地网络权限（Local network permission）》指南系统阐述了Android 17（API 37）正式强制落地的本地网络保护（LNP）架构（取代Android 16阶段性的RESTRICT_LOCAL_NETWORK可选开关）：所有目标为API 37+的应用访问局域网设备必须二选一——要么采用系统介导的免权限隐私选择器（路径A），要么在“附近的设备”权限组下显式申请ACCESS_LOCAL_NETWORK广泛局域网运行时权限（路径B），并配合权限请求重置计数器策略。该硬防线彻底终结了此前恶意APK借普通INTERNET权限静默扫描家庭路由器后台、篡改DNS或渗透企业同网段主机的历史隐患。

## 2. 端侧四阶段交互链

1. 传统Android木马与灰产SDK仅凭自动授予的INTERNET权限即可在后台静默扫描用户Wi-Fi局域网内的路由器管理页、智能摄像头与企业内网服务 → 2. Android 17强制执行本地网络保护，未经系统选择器或ACCESS_LOCAL_NETWORK运行时授权的局域网连接一律拦截 → 3. 攻击者随之在引导页以“检测Wi-Fi安全/优化网速”话术诱导用户点击允许“附近的设备/本地网络”权限 → 4. 端侧SG与HSDR应识别非投屏/非智能家居类侧载App绕过隐私选择器强索ACCESS_LOCAL_NETWORK并高频扫描私网网段（192.168.x/10.x）的行为

## 3. 核心要点提炼

> Android 17强制实施本地网络保护，要求应用改用免权限隐私选择器或显式申请ACCESS_LOCAL_NETWORK运行时权限，阻断恶意App无感扫描家庭与企业局域网。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应对非IoT/非局域网传输类侧载应用申请ACCESS_LOCAL_NETWORK触发高危审计，HSDR需拦截获权后对私网网段发起端口与路由器后台扫描的行为。

## 5. 一手验证来源

- [本地网络权限 | Privacy - Android Developers](https://developer.android.com/privacy-and-security/local-network-permission?hl=zh-cn)
