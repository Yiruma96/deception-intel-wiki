# [事件] FakeCall 默认拨号器劫持与 Snowblind 内核 seccomp 对抗

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 韩国、东南亚及全球（Android）
* **涉事软件与样本**：FakeCall（最新蓝牙/默认拨号器劫持变体）、Snowblind（首例滥用 Linux `seccomp` 绕过反重打包检测的 Android 银行木马）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **FakeCall**：通过语音钓鱼（Vishing）或短信冒充银行低息贷款客服，诱导下载高仿银行官方 App；<br>• **Snowblind**：通过重打包合法高信任度 App 或银行客户端，经侧载渠道投递至东南亚目标设备。 | **【低息贷款 / 银行客服核验】**<br>冒充银行客服以办理低息贷款或账户异常核验为由诱导下载侧载 APK。 |
| **2. 诱导进入/下载** | 侧载安装后，Snowblind 利用注入的原生库与 `seccomp` 过滤器截获目标 App 的文件/签名校验系统调用，使其在篡改后仍能绕过反重打包防线正常运行。 | — |
| **3. 端内强迫交互** | • **FakeCall 强迫切换默认拨号器**：冷启动后阻断流程并诱导受害者将该恶意 App 设为「默认电话应用（Default Dialer）」，同时申请无障碍、蓝牙与录屏权限；<br>• **Snowblind 诱导授权无障碍**：诱导开启无障碍服务以绕过常规安全控件监控，并尝试禁用双因素认证与生物识别。 | **【系统权限阻断 / 客服连线借口】**<br>以「需设为默认电话应用/开启无障碍权限以接通银行专属安全线路」为由诱导授权。 |
| **4. 盗刷/收割** | • **FakeCall 来去电劫持**：当受害者主动拨打银行官方客服热线核实时，恶意默认拨号器在后台静默挂断真实通话、伪造银行官方呼叫界面并将语音无缝转接至诈骗团伙坐席，同时利用无障碍实时窃取屏幕与密码；<br>• **Snowblind 凭据与资金窃取**：借助无障碍读取银行页面敏感字段并静默操作转账。 | — |

### 汇聚信源与样本
* [Zimperium: Mishing in Motion — Uncovering the Evolving Functionality of FakeCall Malware (2024)](https://zimperium.com/blog/mishing-in-motion-uncovering-the-evolving-functionality-of-fakecall-malware)
* [Promon: Snowblind — New Android Malware Exploits Built-in Linux Feature (seccomp) (2024)](https://promon.io/app-threat-reports/snowblind)
