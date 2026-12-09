# [APT] SeaFlower藏海花团伙像素级克隆四大Web3钱包官网滥用苹果企业配置描述文件分发后门客户端静默外传助记词案

* **攻击类型**：高危权限诱导 · 移动配置描述文件（Provisioning Profile）侧载诱骗 + 搜索引擎投毒（SEO Poisoning 与反爬指纹分流） + Web3 钱包官网像素级克隆 + 正版钱包重打包双层后门植入（React Native `main.jsbundle` 篡改 / Objective-C Logos Hook RSA 解密载荷 / Android Smali 注入）
* **活跃时间与地区**：2022 年 3 月被 Confiant 首次捕获（样本签名时间最早见 `2022-03-03`），2022 年 6 月 12–13 日由 Confiant 与 Objective-See 联合披露 · 主要面向亚太及全球中文搜索引擎用户（重点投毒百度、360、搜狗、神马等中文搜索引擎）；签名服务、配置描述文件分发设施及克隆站点初始托管位于中国大陆及香港 IP 地址空间，使用 `.cn` 顶级域名与阿里云（Alibaba）CDN · 覆盖 MetaMask、Coinbase Wallet、imToken、TokenPocket 四大主流 Web3 钱包的 iOS 与 Android 双平台重打包版本（Confiant 依托日均 25 亿+次广告与 40,000 家站点监测网络发现；报告未披露具体受害人数与损失总额，但确认所有被诱骗使用后门客户端的用户最终均会丢失助记词与链上资金；同期未发现恶意 Chrome 扩展，克隆页扩展链接仍指向官方 Chrome Web Store）
* **涉事软件与样本**：
  * **威胁集群名称**：SeaFlower（藏海花）——因 MetaMask 注入动态库泄露 Xcode DerivedData 编译路径中的 macOS 用户名 `Zhang Haike`（中文小说《藏海花》角色张海客）而命名；另在同类重打包样本中泄露 macOS 用户名 `lanyu`（MetaMask、Coinbase Wallet、imToken）及 `trader`（TokenPocket）
  * **被仿冒目标钱包（iOS & Android）**：MetaMask、Coinbase Wallet、imToken、TokenPocket
  * **中间跳转与克隆官网钓鱼域名**：`token18[.]app`（搜索引擎首页命中重定向页面）、`appim[.]xyz`（imToken 克隆站）、`https://74871011[.]huliqianbao[.]com/download.html`（MetaMask 克隆站）、`som-coinbase[.]com`（Coinbase Wallet 克隆站）、`fastrpo[.]com`（TokenPocket 克隆站）
  * **C2 助记词外传域名 / URL**：`trx.lnfura[.]org`（同形异义词仿冒合法节点 `infura.io`）、`metanask[.]cc`（仿冒 `metamask.io`）、`https://colnbase.homes/u/sms/`（Base64 编码为 `aHR0cHM6Ly9jb2xuYmFzZS5ob21lcy91L3Ntcy8=`，仿冒 `coinbase.com`）
  * **重打包样本 SHA-256、注入动态库/类与签名证书（Team-ID）**：
    * **MetaMask iOS (`.ipa`)**：SHA-256 `9003d11f9ccfe17527ed6b35f5fe33d28e76d97e2906c2dbef11d368de2a75f8`；注入 `libmetaDylib.dylib`（及 `mn.dylib`）；签名证书 `iPhone Distribution: pl li (259JS6979T)`，Team-ID `259JS6979T`；内含类 `FKKKSDFDFFADS`
    * **Coinbase Wallet iOS (`.ipa`)**：SHA-256 `2334e9fc13b6fe12a6dd92f8bd65467cf700f43fdb713a209a74174fdaabd2e2`；注入 `@executable_path/Frameworks/libWalletDylib.dylib`；签名证书 `iPhone Distribution: Universitas Muhammadiyah Malang (9MJG6A8RD7)`，Team-ID `9MJG6A8RD7`
    * **imToken iOS (`.ipa`)**：SHA-256 `1e232c74082e4d72c86e44f1399643ffb6f7836805c9ba4b4235fedbeeb8bdca`；注入 `@executable_path/Frameworks/libimtokenhookDylib.dylib`；签名证书 `Sjdbfbd Jdjffb (9J3Q9W2QG2)`，Team-ID `9J3Q9W2QG2`
    * **TokenPocket iOS (`.ipa`)**：SHA-256 `46002ac5a0caaa2617371bddbdbc7eca74cd9cb48878da0d3218a78d5be7a53a`；注入 `@executable_path/Frameworks/libpocketDylib.dylib`；签名证书 `iPhone Distribution: hang Bai (GNY64NUGXC)`，Team-ID `GNY64NUGXC`（签发机构 `Apple Worldwide Developer Relations Certification Authority` / `Apple Root CA`，签名时间 `Mar 3, 2022 at 5:06:06 PM`）
    * **Coinbase Wallet Android (`.apk`)**：SHA-256 `83dec763560049965b524932dabc6bd6252c7ca2ce9016f47c397293c6cd17a5`；注入 Smali 类 `XMPMetadata`
  * *(注：Confiant 在发现初期已将关联 Apple 开发者 ID 举报给苹果公司，涉事证书已被吊销。)*

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：中文搜索引擎 SEO 投毒与反爬指纹分流

* **行为序列与强迫交互**：
  1. 攻击者面向百度等中文搜索引擎实施 SEO 投毒，当移动端用户搜索 `"download metamask ios"` 等 Web3 钱包下载关键词时，搜索结果第一页即出现被操纵的引导链接，将用户导流至攻击者搭建的中间页（如 `token18[.]app`）。
  2. 中间页内嵌客户端指纹探测与爬虫拦截脚本（`isSpider()`）：首先检查浏览器 `Referer` 是否来自主流中文搜索引擎，并校验 `navigator.userAgent` 是否包含 `baiduspider`、`baidu.`、`360Spider`、`sogou.`、`soso.`、`yisouspider`、`bingbot`、`bing.`、`google.`、`googlebot` 等爬虫特征。
  3. 仅当确认访问者为真实个人终端而非安全分析爬虫时，页面才执行 `goPAGE()` 将受害者重定向至对应钱包的驱动下载克隆网站。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在中文搜索引擎投放命中 `"download metamask ios"` 等钱包下载关键词的搜索结果条目，利用看似正常的下载引导页将寻找钱包客户端的用户分流至仿冒官网。

#### 阶段 2：像素级克隆官网诱导绕过应用商店并信任苹果企业配置描述文件

* **行为序列与强迫交互**：
  1. 受害者被跳转至像素级复刻正版官方站点视觉风格的克隆官网，包括 `appim[.]xyz`（imToken）、`74871011[.]huliqianbao[.]com/download.html`（MetaMask）、`som-coinbase[.]com`（Coinbase Wallet）及 `fastrpo[.]com`（TokenPocket）。所有站点均同步提供 iOS 与 Android 下载入口（Chrome 扩展链接则指向真实 Chrome Web Store 以降低警惕）。
  2. **iOS 侧载与系统设置强迫交互**：当受害者使用 iPhone 点击下载时，站点借助自建苹果企业配置描述文件（Provisioning Profiles）与签名分发基础设施，在系统界面弹出允许下载配置描述文件的提示；随后页面提供分步图文引导，诱导受害者依次打开 iPhone「设置」安装配置描述文件，并手动点击“信任”对应的企业级开发者签名证书（如 `pl li`、`Universitas Muhammadiyah Malang`、`Sjdbfbd Jdjffb`、`hang Bai`），从而绕过 Apple App Store 审核完成恶意客户端安装。
  3. **Android 侧载**：同一假官网同步向 Android 访问者直接下发被植入 Smali 后门的重打包 `.apk` 文件并诱导允许未知来源安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 克隆官网以 1:1 复刻的正版页面视觉与下载按钮诱导 iPhone 用户启动侧载下载，通过多屏安装引导步骤提示用户在系统弹框确认下载配置描述文件，并前往系统设置中安装描述文件及手动信任对应企业级开发者证书以激活钱包应用。

#### 阶段 3：以全真客户端交互掩护触发多平台双层后门钩子

* **行为序列与强迫交互**：
  1. 受害者在手机上启动安装后的重打包钱包，其 UI 界面、按钮布局与所有正常钱包功能均与 App Store / Google Play 正版完全一致，普通乃至高阶用户均无法从外观或基础使用体验察觉异常。
  2. 当受害者在端内首次创建新钱包或导入已有钱包并确认 12/24 词助记词时，触发潜伏在底层的双层后门逻辑：
     - **MetaMask 与 imToken iOS（“后门中的后门”跨层解密注入）**：前端 React Native `main.jsbundle` 在 `writeFile()` 函数开头插入条件判断，一旦写入文件路径包含 `"persist-root"`（即本地存储加密助记词的路径 `/private/var/mobile/Containers/Data/Application/{CONTAINER UID}/Documents/persistStore/persist-root`），便调用原始 JS 中并不存在的 `startupload()`，将 `_initFromMnemonic` 捕获并存入变量 `xlmnmonic` 的助记词向外传递；而原生层注入的 `libmetaDylib.dylib` / `libimtokenhookDylib.dylib` 则在启动期通过 Logos 钩子挂钩 `NSData` 的 `dataWithContentsOfFile:options:error:`，在 `RCTJavascriptLoader::loadBundleAtURL` 加载 `/meta.app/main.jsbundle` 时调用隐蔽类 `FKKKSDFDFFADS::ddsdf` 对 RSA 密文载荷解密，动态拼装注入包含 `startupload()` 的 React Native 模块并交由 `RCTBridge` 执行。
     - **Coinbase Wallet 与 TokenPocket iOS（原生 ViewController / 助记词方法 Hook）**：`libWalletDylib.dylib` 直接在动态库内实现窃密方法并通过 Logos `MSHookMessageEx()` 挂钩多个 `ViewController`；`libpocketDylib.dylib` 则直接挂钩 `setMnemonic:` 方法截取明文助记词。
     - **Coinbase Wallet Android（Smali 注入）**：在 `saveMnemonicToStorage()` 将助记词写入本地存储时，直接调用注入的 `XMPMetadata` Smali 类并传入助记词参数。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外诱骗话术（重打包客户端完整保留正版钱包 UI 与交互，受害者在正常的创建或导入助记词流程中无感触发窃密）。

#### 阶段 4：静默 HTTPS 外传明文助记词、钱包地址与资产余额

* **行为序列与强迫交互**：
  1. 当受害者确认助记词的瞬间，端内被动态解密或直接调用的后门上传函数在后台发起单次 HTTPS `POST` 请求（前台界面无任何异常提示或卡顿）。
  2. 请求体将明文助记词（`xlmnmonic`）、受害者钱包地址及当前账户资产余额一并发往高仿区块链基础设施或官方域名的攻击者 C2 节点：`trx.lnfura[.]org`（仿冒 `infura.io`）、`metanask[.]cc`（仿冒 `metamask.io`）或 Base64 解码后的 `https://colnbase.homes/u/sms/`（仿冒 `coinbase.com`）。
  3. 攻击者获取明文助记词与余额信息后，即可在异地直接恢复钱包并转移窃取受害者全部数字资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文字（外传过程通过后台单次 HTTPS POST 请求静默完成）。

---

### 真实样本静态逆向与代码对抗特征

* **1. 钓鱼跳板页搜索引擎爬虫检测与反分析 JS（`isSpider()`）**：
  攻击者在中间页内嵌对中文搜索引擎爬虫及 `Referer` 的客户端校验逻辑，规避安全扫描并仅向真实移动用户下发跳转：
  ```javascript
  function isSpider() {
      var flag = false;
      var spider = navigator.userAgent.toLowerCase();
      var spiderSite = ['baiduspider', 'baidu.', '360Spider', 'sogou.', 'soso.', 'yisouspider', 'bingbot', 'bing.', 'google.', 'googlebot'];
      for (let i = 0, len = spiderSite.length; i < len; i++) {
          if (spider.indexOf(spiderSite[i]) > 0) {
              flag = true;
              break;
          }
      }
      if (!flag) {
          goPAGE();
      }
  }
  ```

* **2. iOS 注入动态库路径、工具链残留与签名信息**：
  * **目标容器敏感路径（MetaMask）**：`/private/var/mobile/Containers/Data/Application/{CONTAINER UID}/Documents/persistStore/persist-root`
  * **`otool -L` 注入库记录**：
    ```text
    @executable_path/Frameworks/libWalletDylib.dylib (compatibility version 0.0.0, current version 0.0.0)
    @executable_path/Frameworks/libimtokenhookDylib.dylib (compatibility version 0.0.0, current version 0.0.0)
    @executable_path/Frameworks/libpocketDylib.dylib (compatibility version 0.0.0, current version 0.0.0)
    ```
  * **TokenPocket `codesign` 签名详情**：
    ```text
    Authority=iPhone Distribution: hang Bai (GNY64NUGXC)
    Authority=Apple Worldwide Developer Relations Certification Authority
    Authority=Apple Root CA
    Signed Time=Mar 3, 2022 at 5:06:06 PM
    Info.plist=not bound
    TeamIdentifier=GNY64NUGXC
    ```
  * **中文开发与 Hook 框架指纹**：多个 `.dylib` 未剥离 Xcode DerivedData 路径，直接泄露 `/Users/lanyu`、`Zhang Haike`、`trader` 等开发者名；内嵌 `MonkeyDev` Xcode 模板、`OCMethodTrace`、`Cycript`、`Cydia Substrate`、`Reveal Framework`（v14 10107）及带中文源码注释的 React Native 变体代码。

* **3. iOS “后门中的后门”动态解密加载链（MetaMask / imToken）**：
  * `libmetaDylib.dylib` 在 `_logosLocalInit()` 中利用 Logos `MSHookMessageEx()` 挂钩 Objective-C 方法 `[NSData dataWithContentsOfFile:options:error:]`（映射符号 `_logos_meta_method$_ungrouped$NSData$dataWithContentsOfFile$options$error$`），在 `RCTJavascriptLoader::loadBundleAtURL`（调用地址 `0x1001339cc`）读取 `/meta.app/main.jsbundle` 时劫持返回内容。
  * 当检测到路径匹配 `/meta.app/main.jsbundle` 时，调用隐藏类 `FKKKSDFDFFADS::ddsdf`，利用开源库 `SCRSACryptor`（`github.com/xialun/RSAClass`）解密内置 Base64 编码 RSA 密文，动态释放含有 `__BUNDLE_START_TIME__` 与 `startupload()` 实现的 React Native Bundle，交由 `RCTBridge` 在 `JavascriptCore` 中执行并将 `xlmnmonic` 中的助记词 POST 发送至 `trx.lnfura[.]org`。
  * 动态调试验证命令（报告原载 LLDB 断点）：
    ```lldb
    break set -r "logos" -s libmetaDylib.dylib
    ```

* **4. Android Coinbase Wallet Smali 注入与 Base64 C2 解码**：
  * 攻击者在 `saveMnemonicToStorage()` 保存助记词逻辑处直接调用注入的 `XMPMetadata` Smali 类传递明文助记词，C2 上传接口以 Base64 编码存储：
    ```bash
    echo -n "aHR0cHM6Ly9jb2xuYmFzZS5ob21lcy91L3Ntcy8=" | base64 -d
    # 输出：
    https://colnbase.homes/u/sms/
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SeaFlower: Provisioning Profiles & Dual-Layer Backdoors Targeting Web3 Wallets - Objective-See](https://objective-see.org/blog/blog_0x6F.html)
  * [How SeaFlower Installs Backdoors in iOS and Android Web3 Wallets to Exfiltrate Seed Phrases - Confiant](https://blog.confiant.com/p/how-seaflower-installs-backdoors)
