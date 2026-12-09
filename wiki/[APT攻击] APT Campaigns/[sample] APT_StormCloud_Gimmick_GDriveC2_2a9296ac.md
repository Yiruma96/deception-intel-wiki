# [sample] Storm Cloud APT 跨平台 macOS 后门 Gimmick 样本分析：冒充 CorelDRAW 与滥用 Google Drive API 隐蔽 C2 案（2a9296ac）

* **攻击类型**：跨平台 APT macOS 后门植入与合法云服务 API 隐蔽 C2 通信（`CorelDRAW` 商业办公图形工具文件伪装 + Ad-Hoc 无证书签名 + `LaunchDaemons`/`LaunchAgents` 冒充正版组件持久化 + 经 APNIC 探测外网 IP + 全量寄生 Google Drive v2/v3 API 收发指令、定时上传窃密文件并清理回收站痕迹）
* **活跃时间与地区**：历史在野持续活跃（由 Volexity 披露归因于 Storm Cloud APT 组织，Objective-See 恶意样本库收录） · 面向企业/办公场景 macOS 终端投递 · 具体受害终端数与涉案金额原始材料未披露
* **涉事软件与样本**：
  * **恶意家族与威胁组织**：`Gimmick`（`Gimmick-StormCloud`） / Storm Cloud APT
  * **伪装载体与体量**：`Gimmick/CorelDRAW`（冒充商业图形设计软件 `CorelDRAW`） · 二进制体量 `730,896` 字节（Mach-O Universal Fat 双架构，魔数 `cafebabe00000002`）
  * **签名标识**：Ad-Hoc 临时签名（`signing_id=mac_g-555549445cd8df8d99113f7e80441e2f666a6787`，无有效 Developer ID 证书链）
  * **持久化伪装文件**：`Library/LaunchDaemons/com.CorelDRAW.va.plist`、`Library/LaunchAgents/com.CorelDRAW.va.plist`
  * **滥用外部接口与云端 C2 端点**：
    * 公网 IP 探测：`hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php`
    * Google Drive v2/v3 API：`hxxps://www[.]googleapis[.]com/drive/v3/files`、`hxxps://www[.]googleapis[.]com/upload/drive/v3/files?uploadType=multipart`、`hxxps://www[.]googleapis[.]com/drive/v2/files/trash`
  * **主载荷 SHA-256**：`2a9296ac999e78f6c0bee8aca8bfa4d4638aa30d9c8ccc65124b1cbfc9caab5f`
  * **原始归档包 `Gimmick.zip` SHA-256**：`858ef82c0fe45f35293a46fdc460dfc868ab79443f8ecde0d01707415274b92f`
  * **本地归档路径**：
    * 样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Gimmick-StormCloud_2a9296ac999e_Gimmick.zip`
    * 样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Gimmick-StormCloud_2a9296ac999e78f6.bin`
    * 本地解包与原始库路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2a9296ac999e78f6\CorelDRAW`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Gimmick.zip`（密码 `infect3d`）
    * 关联主事件档案：`wiki/[APT攻击] APT Campaigns/[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门.md`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业图形工具文件伪装与无弹窗静默落地

* **行为序列与强迫交互**：
  1. 攻击者将 `730,896` 字节的 Universal Fat Mach-O 后门二进制文件直接命名为 `CorelDRAW`，冒充常见商业办公图形设计工具向目标 macOS 用户投递。
  2. 该二进制静态未包含任何对话框 UI 调用或引导弹窗字符串，完全借助“常用办公软件即开即用”的身份伪装降低受害者戒心，一旦被触发运行即直接进入后台驻留，不向用户呈现任何可见交互窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术（该载荷无 GUI 对话框界面，欺骗性体现为文件名 `CorelDRAW` 与持久化组件名 `com.CorelDRAW.va.plist` 的正版软件冒充）。

#### 阶段 2：Ad-Hoc 临时签名驻留与 LaunchDaemons/LaunchAgents 持久化

* **行为序列与强迫交互**：
  1. 载荷携带 Ad-Hoc 临时签名 `mac_g-555549445cd8df8d99113f7e80441e2f666a6787`，未签名任何受信任的 Apple Developer ID 证书链。
  2. 运行后在系统或用户自启动目录写入伪装成 CorelDRAW 正版组件名称的配置文件 `Library/LaunchDaemons/com.CorelDRAW.va.plist` 与 `Library/LaunchAgents/com.CorelDRAW.va.plist`，并通过导入的 `_system` / `_popen` 执行 `launchctl load/unload -w %s` 完成服务加载与持久化驻留，以此降低安全排查人员的怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 3：APNIC 公网 IP 探测与 Google Drive API 死信箱指令交互

* **行为序列与强迫交互**：
  1. 为避免自建可疑 C2 域名触发网络侧域名黑名单封堵，样本先执行命令 `curl -o %s hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php --connect-timeout 10 -m 20`，向 APNIC 公共接口查询受控主机的公网 IP 作为主机指纹标识。
  2. 随后，恶意进程全量寄生于合法云端接口 `googleapis.com` 充当隐蔽 C2 隧道：利用内置访问凭据（`_drive_accessToken`）向 `hxxps://www[.]googleapis[.]com/drive/v3/files` 发起查询列举云端指令文件，使用 `JSONObjectWithData:options:error:` 解析 API 响应，并通过 `AES128DecryptWithKey:decryptData:` 解密配置与指令内容。
  3. 接收到控制端下发的载荷或文件传输任务后，调用 `httpDownFile:resultBlock:` 将下一阶段文件落地至受控端执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：本地命令执行、定时外传窃密与云端回收站清痕

* **行为序列与强迫交互**：
  1. 样本动态链接 `/System/Library/Frameworks/Security.framework`（具备系统钥匙串访问能力），同时导入 `_system`、`_popen`、`_sysctl` 与 `_sysctlbyname`，用于采集系统底层信息并执行控制端下发的任意 Shell 命令。
  2. 窃取到的本地文档与情报通过定时器任务（`startTimerUploadDrive`、`checkDriveFailUploadTask`）调用 `uploadFileWithCreds:item:succed:fail:` 经 `hxxps://www[.]googleapis[.]com/upload/drive/v3/files?uploadType=multipart` 静默回传至攻击者控制的 Google Drive 空间。
  3. 数据同步完成后，恶意后门主动调用 `hxxps://www[.]googleapis[.]com/drive/v2/files/trash` 清理云端文件与回收站记录，抹除 C2 通信残留痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 格式与签名特征**：
  * 二进制形态：Universal Fat Mach-O（Magic `cafebabe00000002`），实测体积 `730,896` 字节。
  * 签名状态：无有效签名证书链，Ad-Hoc `signing_id=mac_g-555549445cd8df8d99113f7e80441e2f666a6787`。
  * 系统框架链接：`/System/Library/Frameworks/Security.framework`。
* **导入符号表与 Objective-C 核心方法**：
  * `LC_SYMTAB` 导入 C 原语：`_system`、`_popen`、`_sysctl`、`_sysctlbyname`。
  * ObjC 核心方法：`AES128DecryptWithKey:decryptData:`、`JSONObjectWithData:options:error:`、`uploadFileWithCreds:item:succed:fail:`、`checkDriveFailUploadTask`、`startTimerUploadDrive`、`_drive_accessToken`、`httpDownFile:resultBlock:`。
* **内嵌关键字符串（持久化、IP 探测与 Google Drive C2 端点）**：
  * 持久化配置与命令：`Library/LaunchDaemons/com.CorelDRAW.va.plist`、`Library/LaunchAgents/com.CorelDRAW.va.plist`、`launchctl load/unload -w %s`。
  * 外网 IP 获取：`curl -o %s hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php --connect-timeout 10 -m 20`。
  * Google Drive v2/v3 C2 接口：`hxxps://www[.]googleapis[.]com/drive/v3/files`、`hxxps://www[.]googleapis[.]com/upload/drive/v3/files?uploadType=multipart`、`hxxps://www[.]googleapis[.]com/drive/v2/files/trash`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立抓取网页链接（本档案依据 Objective-See 恶意样本库收录实体及本地二进制静态逆向实测整理，该家族由 Volexity 披露归因于 Storm Cloud APT 组织）。
* **真实下载样本**：
  * **Gimmick `CorelDRAW` 原始归档与解包 Mach-O 载荷**：SHA-256 `2a9296ac999e78f6c0bee8aca8bfa4d4638aa30d9c8ccc65124b1cbfc9caab5f`（归档包 `Gimmick.zip` SHA-256 `858ef82c0fe45f35293a46fdc460dfc868ab79443f8ecde0d01707415274b92f`） | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Gimmick-StormCloud_2a9296ac999e_Gimmick.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Gimmick-StormCloud_2a9296ac999e78f6.bin`（解包实体路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2a9296ac999e78f6\CorelDRAW`）
