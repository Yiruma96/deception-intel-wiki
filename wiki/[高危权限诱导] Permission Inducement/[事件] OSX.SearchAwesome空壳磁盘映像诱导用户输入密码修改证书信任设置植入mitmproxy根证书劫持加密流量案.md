---
title: "[事件] OSX.SearchAwesome空壳磁盘映像诱导用户输入密码修改证书信任设置植入mitmproxy根证书劫持加密流量案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-10"
hop: "Hop-93B"
ui_self_check: "Mac用户从种子站挂载打开毫无真实软件界面的伪装DMG安装器，按系统弹窗输入密码批准“正在修改证书信任设置（Certificate Trust Settings）”后，钥匙串被永久植入mitmproxy根证书解密篡改所有HTTPS网页。"
---

# [事件] OSX.SearchAwesome空壳磁盘映像诱导用户输入密码修改证书信任设置植入mitmproxy根证书劫持加密流量案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从种子站挂载打开毫无真实软件界面的伪装DMG安装器，按系统弹窗输入密码批准“正在修改证书信任设置（Certificate Trust Settings）”后，钥匙串被永久植入mitmproxy根证书解密篡改所有HTTPS网页。

## 1. 事件摘要与核心载体
Malwarebytes披露滥用合法开源中间人工具长期劫持Mac加密通信的恶意安装器OSX.SearchAwesome：通过BT种子站点传播的DMG磁盘映像不含任何承诺的正常软件功能，运行后直接在后台部署SPI网络配置篡改组件与开源工具mitmproxy，并弹出macOS系统级“更改证书信任设置（Certificate Trust Settings）”密码验证框；一旦用户输入密码点允许，mitmproxy自签名根证书即被写入钥匙串设为全局受信任CA，解密所有HTTPS网页注入恶意脚本——且即便主木马被清除，残留根证书与mitmproxy仍使整机门户大开。

## 2. 端侧交互行为链（4 阶段）
1. 在BT资源与下载站投放伪装热门工具但毫无真实前台功能的空壳DMG磁盘映像安装器 → 2. 用户运行安装器瞬间后台静默释放SPI网络代理劫持程序与开源中间人组件mitmproxy → 3. 触发macOS钥匙串“更改证书信任设置”安全密码框诱导用户输入本机密码批准根证书信任 → 4. 解密监听并篡改全机浏览器HTTPS加密网页流量，且卸载主程序后恶意根证书依然残留生效

## 3. 权威披露原话与界面诱骗信号
> Malwarebytes报告披露，OSX.SearchAwesome通过无任何真实功能的DMG安装器诱导用户授权修改macOS证书信任设置，将开源工具mitmproxy及其根证书植入钥匙串以解密劫持所有HTTPS加密网页流量。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监控无实质UI功能的DMG安装器捆绑下发mitmproxy二进制，并对非研发工具触发“Certificate Trust Settings”系统根证书信任变更弹窗实施强风险高亮。

## 5. 权威一手信源
- [Mac Malware OSX.SearchAwesome Intercepts Encrypted HTTPS Traffic via mitmproxy Certificate - Malwarebytes](https://www.malwarebytes.com/blog/news/2018/10/mac-malware-intercepts-encrypted-web-traffic-for-ad-injection)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_RSPlug_FakeAppleCodecPlugin_2f60b7fe|[sample] macOS_RSPlug_FakeAppleCodecPlugin_2f60b7fe（OSX.RSPlug假视频解码插件：伪造com.apple标识与苹果版权并借postinstall劫持DNS）]]（`sha256:2f60b7fe247a` · 本地实样已落盘）
