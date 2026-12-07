# [事件] MITRE ATT&CK macOS登录项自启规范（T1547.015，2026-11更新）：backgrounditems.btm持久化注册与登录期拉起假凭据弹窗实现权限提升

- **追踪批次**：`Hop-164B`
- **涉及地区**：全球
- **披露/更新时间**：2026-11
- **§0 准入自检**：MITRE ATT&CK 2026-11-03更新企业子技术规范T1547.015（Boot or Logon Autostart Execution: Login Items）明确macOS登录项存储于backgroundtaskmanagementagent/backgrounditems.btm，并特别指出攻击者不仅借其持久化，还常在用户刚登录桌面瞬间自动拉起可执行文件弹出假凭据框以达成权限提升（M2+M4）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Boot or Logon Autostart Execution: Login Items (T1547.015)》（2026年11月3日更新）：macOS登录项（由后台任务管理数据库`backgroundtaskmanagementagent/backgrounditems.btm`记录）会在用户每次登录桌面时自动启动关联的应用、脚本或服务器连接。规范特别警示：登录项不仅用于常规持久化（Persistence），更是实现**权限提升（Privilege Escalation）**的高转化入口——恶意载荷注册为登录项后，刻意选在受害者刚刚输入开机密码进入桌面的瞬间自动拉起，趁用户尚处于“系统启动鉴权”的心理惯性中立刻弹出仿系统凭据提示框，诱骗用户再次键入管理员密码从而完成提权。

## 2. 端侧四阶段交互链

1. 受害者运行假DMG安装器或恶意工具，载荷将自身注册进macOS登录项（写入`backgrounditems.btm`） → 2. 下次设备重启且受害者刚登录进入桌面瞬间，恶意登录项随系统自动静默启动 → 3. 恶意进程抓住刚开机用户对系统提示戒心最低的窗口，立即弹出“系统组件需要您的密码以完成登录初始化”假凭据框 → 4. 受害者误以为是开机自检所需而输入管理员密码，攻击者顺势完成提权与整机控制

## 3. 核心要点提炼

> 登录项自启（`T1547.015`）结合“刚开机登录瞬间立即弹假密码框”的时机利用，使持久化直接转化为高成功率M4提权入口。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR需持续审计`backgrounditems.btm`新增项与BTM注册事件，对用户登录后60秒内由非Apple原生登录项突然拉起的密码输入弹窗或提权请求实施强拦截与进程核验；3B Agent应对陌生应用开机自启即索要系统密码的行为明确警示。

## 5. 一手验证来源

- [Boot or Logon Autostart Execution: Login Items, Sub-technique T1547.015 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1547/015/)
