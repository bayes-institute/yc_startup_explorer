# Estimote UWB Tags

**URL:** http://estimote.com/

---

## estimote

## UWB Tags

## programmable in JavaScript

UWB Tags are handy little gadgets that can detect other nearby tags with inch-level precision. They can trigger actions based on how close they are to each other. With built-in IMU and pressure sensors, they can also track movement and elevation. They can send real-time location and other data over LTE directly to your endpoints, making them a perfect platform for asset tracking, productivity and safety applications.

They are used to easily and precisely locate things both indoors and outdoors. Since they are programmable and have connectivity, they are often used for automation. For example, team members can wear them and things can happen automatically just by entering different rooms or approaching equipment.

Each UWB Tag has a very precise clock and an ultra wideband transmitter. When they communicate, they measure the time these radio signals travel from one to another. By multiplying this time by the speed of light, they estimate distances to each other with inch-level accuracy. This precision allows them to deliver magical experiences or automations.

UWB is a popular emerging technology for positioning. Every Apple iPhone since 2019 has a UWB chip that is used for precision finding, and there are 300+ million of them. Cars like Tesla and BMW use them for keyless car entry and hands-free experiences. If you are already familiar with Bluetooth Low Energy and its applications for IoT, beacons and proximity use-cases, you should think about UWB as the next-gen positioning technology. It is far more accurate, equally low power, relatively inexpensive and also easy to deploy quickly at massive scale.

To learn and evaluate UWB technology, simply buy our UWB Tags dev kit. It includes everything you need to quickly build location-based applications.

UWB Tags can be programmed directly from your computer using Bluetooth. By using the Chrome browser and our Web IDE, you simply connect with a nearby UWB Tag via Web Bluetooth. You can write JavaScript code and upload it directly to your tag. It will act as you programmed it to.

Here is an example JavaScript micro-app for Estimote UWB Tag that turns on LEDs and prints to console when the main button on the tag is pressed:

You can also upload JavaScript code to your tags remotely via LTE. Below is an example asset tracker app which reports every 1 hour their outdoor position using ID of the nearby cell tower:

Yes, UWB Tags have a built-in modem, just like your smartphone. They connect to the nearest cell tower using LTE-M or NB-IoT and can send data directly to your own cloud. In our Web IDE, there is a section called "Cloud code" which is executed as a serverless Lambda. You can program it to structure and send data to your own end-points.

Here is an example app that forward data to your AWS end point:

Because it is the most popular language among developers. There are milions of web developers who are fluent in JS, working on client or server-side. This is far more than embedded engineers who are typically required to program IoT devices. JavaScript has native support for events, and in the modern IoT it's all about events and reactions to things that happen in the physical world. JavaScript can also be generated with modern AI tools, allowing you to come up with any real-world application you want.

It is simply the best way to learn and evaluate UWB technology. You don't need embedded engineering skills since you can program UWB tags in JavaScript direcly from your laptop. You can use them to prototype various use cases, from asset tracking to smart badges. Since they have LTE, you can also use them to pilot your solution and collect data or update remotely. It is the best IoT prototyping platform on the market.

Each tag has a 400 mAh rechargeable battery. Battery life depends on the configuration. For simple UWB or BLE beaconing, they can last years on a single charge. When programmed to act as wearables detecting proximity and sending data, they can last a few weeks. For continuous scanning and real-time asset tracking, they require permanent power via USB-C.

It depends on tag orientation, but on average, without any filtering, you should expect approx. 20cm. With sensor fusion including the IMU, accuracy could improve to sub-10cm. Their responsiveness can be as low as 10ms, and the range is up to 30-40m, extendable to 100-200m with an LNA amplifier.

UWB signals are 3-9 GHz frequency and can easily go through concrete, wood or glass. As every radio wave it might be blocked by metal structures so in a complex industrial environments it is important to install more of them to ensure line of sight. They be deployed indoor or outdoor and they survive from -40°C up to +40°C.
