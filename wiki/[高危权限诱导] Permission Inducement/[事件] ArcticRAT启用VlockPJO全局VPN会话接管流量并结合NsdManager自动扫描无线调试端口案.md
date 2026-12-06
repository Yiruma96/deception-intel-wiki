---
title: "[事件] ArcticRAT启用VlockPJO全局VPN会话接管流量并结合NsdManager自动扫描无线调试端口案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-97A"
ui_self_check: "受害者被加密资产工具诱饵欺骗安装应用并点击允许“网络连接请求”与开发者无线调试后，木马一方面建立名为VlockPJO的全路由IPv4与IPv6本地VPN黑洞劫持流量，另一方面自动嗅探回传随机无线ADB配对端口。"
---

# [事件] ArcticRAT启用VlockPJO全局VPN会话接管流量并结合NsdManager自动扫描无线调试端口案

## 0. §四.4 界面诱骗一句话自检
> 受害者被加密资产工具诱饵欺骗安装应用并点击允许“网络连接请求”与开发者无线调试后，木马一方面建立名为VlockPJO的全路由IPv4与IPv6本地VPN黑洞劫持流量，另一方面自动嗅探回传随机无线ADB配对端口。

## 1. 事件摘要与核心载体
Zimperium zLabs于2026年11月深度拆解由定向加密窃密工具演进为AI辅助安卓远控的ArcticRAT底层权限武器库：除了诱导开启无障碍服务外，木马通过欺骗性设置引导请求`VpnService`权限，调用`VpnService.Builder.setSession("VlockPJO")`同时注入`0.0.0.0/0`与`::/0`双栈默认路由接管整机网络流量；同时内置`adb_search_pair`与`con_adb_systeam`协程模块，一旦诱导用户在开发者选项点开“使用配对码配对设备”，立即调用Android原生`NsdManager`局域网服务发现接口自动解析本机IP与随机动态配对端口回传C2，配合6位配对码完成TLS握手夺取永久ADB特权。

## 2. 端侧交互行为链（4 阶段）
1. 伪装加密货币辅助或实用工具诱导侧载，弹出系统VPN连接确认框诱导批准建立名为`VlockPJO`的虚拟网卡会话 → 2. 注入IPv4与IPv6全网段默认路由（`0.0.0.0/0`及`::/0`），在设备端接管并按需阻断或重定向安全检测通信 → 3. 引导开启无线调试配对界面，同步调用原生`NsdManager`自动扫描发现`_adb-tls-pairing._tcp`动态随机端口回传C2 → 4. 结合截获或人工回填的6位配对码执行本机TLS认证握手，驻留高特权ADB控制通道洗劫十余款加密钱包应用

## 3. 权威披露原话与界面诱骗信号
> Zimperium逆向报告揭示，ArcticRAT不仅调用VpnService.Builder建立名为VlockPJO的IPv4与IPv6全路由隧道控制整机流量，还滥用Android原生NsdManager自动发现本机无线ADB随机配对端口回传C2以完成TLS握手提权。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层阻断非网络管理类侧载应用同时声明`BIND_VPN_SERVICE`全零路由与调用`NsdManager`枚举本机`_adb-tls-pairing`服务端口的协同提权链路。

## 5. 权威一手信源
- [Uncovering ArcticRAT: VlockPJO VpnService Tunnel and NsdManager Wireless ADB Pairing - Zimperium](https://zimperium.com/blog/arcticrat-ai-powered-android-rat)
