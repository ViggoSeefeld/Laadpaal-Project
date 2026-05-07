-- MySQL dump 10.13  Distrib 8.0.45, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: evbox_manager
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `EVBOXLocations`
--

DROP TABLE IF EXISTS `EVBOXLocations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `EVBOXLocations` (
  `locationID` int NOT NULL AUTO_INCREMENT,
  `locationName` varchar(50) NOT NULL,
  `address` varchar(100) DEFAULT NULL,
  `city` varchar(50) DEFAULT NULL,
  `createdAt` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`locationID`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `EVBOXLocations`
--

LOCK TABLES `EVBOXLocations` WRITE;
/*!40000 ALTER TABLE `EVBOXLocations` DISABLE KEYS */;
INSERT INTO `EVBOXLocations` VALUES (1,'Utrecht Centraal','Stationsplein 1','Utrecht','2026-04-23 07:38:21'),(2,'Bedrijventerrein West','Industrieweg 15','Amsterdam','2026-04-23 07:38:21'),(3,'Winkelcentrum Zuid','Plein 5','Eindhoven','2026-04-23 07:38:21');
/*!40000 ALTER TABLE `EVBOXLocations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `chargeSessions`
--

DROP TABLE IF EXISTS `chargeSessions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `chargeSessions` (
  `sessionID` int NOT NULL AUTO_INCREMENT,
  `cardUID` varchar(25) NOT NULL,
  `EVBOXID` int NOT NULL,
  `locationID` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `sessionStart` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `sessionEnd` datetime DEFAULT NULL,
  `energyUsage` decimal(10,2) DEFAULT NULL,
  `totalCost` decimal(10,2) DEFAULT NULL,
  `status` enum('active','completed','failed','interrupted') NOT NULL DEFAULT 'active',
  `createdAt` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updatedAt` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`sessionID`),
  KEY `idx_sessions_active` (`EVBOXID`,`sessionEnd`),
  KEY `idx_sessions_user` (`cardUID`),
  CONSTRAINT `chargeSessions_ibfk_1` FOREIGN KEY (`cardUID`) REFERENCES `userCards` (`cardUID`),
  CONSTRAINT `chargeSessions_ibfk_2` FOREIGN KEY (`EVBOXID`) REFERENCES `evboxes` (`EVBOXID`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `chargeSessions`
--

LOCK TABLES `chargeSessions` WRITE;
/*!40000 ALTER TABLE `chargeSessions` DISABLE KEYS */;
INSERT INTO `chargeSessions` VALUES (1,'04BA2A2ADA1790',1,'Culemborg','2025-10-07 11:30:00','2025-10-07 14:00:00',15.75,5.06,'completed','2026-02-24 08:34:33','2026-03-05 12:47:02'),(2,'0497147A5B1994',2,'Utrecht','2025-10-08 12:00:00','2025-10-08 13:45:00',10.50,3.28,'completed','2026-02-24 08:34:33','2026-03-05 12:47:24'),(3,'04BA2A2ADA1790',1,'Amsterdam','2025-10-08 13:00:00',NULL,NULL,NULL,'active','2026-02-24 08:34:33','2026-03-05 12:47:31'),(4,'04BA2A2ADA1790',1,'','2026-02-26 10:08:47',NULL,NULL,NULL,'active','2026-02-26 10:08:47','2026-02-26 10:08:47');
/*!40000 ALTER TABLE `chargeSessions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `electricityPrice`
--

DROP TABLE IF EXISTS `electricityPrice`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `electricityPrice` (
  `priceID` int NOT NULL AUTO_INCREMENT,
  `logTime` datetime NOT NULL,
  `price` decimal(10,4) NOT NULL,
  PRIMARY KEY (`priceID`),
  UNIQUE KEY `unique_logtime` (`logTime`),
  KEY `idx_electricity_time` (`logTime`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `electricityPrice`
--

LOCK TABLES `electricityPrice` WRITE;
/*!40000 ALTER TABLE `electricityPrice` DISABLE KEYS */;
INSERT INTO `electricityPrice` VALUES (1,'2025-10-07 10:00:00',0.2850),(2,'2025-10-08 10:00:00',0.3125),(3,'2025-10-09 10:00:00',0.2990);
/*!40000 ALTER TABLE `electricityPrice` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `evboxes`
--

DROP TABLE IF EXISTS `evboxes`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `evboxes` (
  `EVBOXID` int NOT NULL AUTO_INCREMENT,
  `locationID` int NOT NULL,
  `serialNumber` varchar(25) NOT NULL,
  `softwareVersion` varchar(20) NOT NULL,
  `status` enum('Offline','Available','Ready','Charging','Cable Connected','Finished','Error','Maintainance') NOT NULL DEFAULT 'Offline',
  `createdAt` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updatedAt` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`EVBOXID`),
  KEY `locationID` (`locationID`),
  CONSTRAINT `evboxes_ibfk_1` FOREIGN KEY (`locationID`) REFERENCES `EVBOXLocations` (`locationID`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `evboxes`
--

LOCK TABLES `evboxes` WRITE;
/*!40000 ALTER TABLE `evboxes` DISABLE KEYS */;
INSERT INTO `evboxes` VALUES (1,1,'1231456745','v2.1.0','Offline','2026-04-23 07:38:21','2026-04-23 07:38:21'),(2,2,'2231456745','v2.0.5','Offline','2026-04-23 07:38:21','2026-04-23 07:38:21'),(3,3,'3231456745','v1.9.8','Offline','2026-04-23 07:38:21','2026-04-23 07:38:21');
/*!40000 ALTER TABLE `evboxes` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `unregisteredUsers`
--

DROP TABLE IF EXISTS `unregisteredUsers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `unregisteredUsers` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `phone` varchar(50) DEFAULT NULL,
  `pass_number` varchar(50) DEFAULT NULL,
  `status` varchar(20) DEFAULT 'Actief',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `unregisteredUsers`
--

LOCK TABLES `unregisteredUsers` WRITE;
/*!40000 ALTER TABLE `unregisteredUsers` DISABLE KEYS */;
/*!40000 ALTER TABLE `unregisteredUsers` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `userCards`
--

DROP TABLE IF EXISTS `userCards`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `userCards` (
  `cardID` int NOT NULL AUTO_INCREMENT,
  `userID` int NOT NULL,
  `cardUID` varchar(25) NOT NULL,
  `isActive` tinyint(1) NOT NULL DEFAULT '1',
  `createdAt` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`cardID`),
  UNIQUE KEY `cardUID` (`cardUID`),
  KEY `userID` (`userID`),
  CONSTRAINT `userCards_ibfk_1` FOREIGN KEY (`userID`) REFERENCES `users` (`userID`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `userCards`
--

LOCK TABLES `userCards` WRITE;
/*!40000 ALTER TABLE `userCards` DISABLE KEYS */;
INSERT INTO `userCards` VALUES (1,1,'04BA2A2ADA1790',1,'2026-04-23 07:38:21'),(2,1,'0497147A5B1994',1,'2026-04-23 07:38:21'),(3,1,'04D5C8F1E3A201',0,'2026-04-23 07:38:21');
/*!40000 ALTER TABLE `userCards` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `userID` int NOT NULL AUTO_INCREMENT,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `firstName` varchar(30) NOT NULL,
  `nameParticle` varchar(10) DEFAULT '',
  `lastName` varchar(30) NOT NULL,
  `adress` varchar(100) NOT NULL,
  `zipcode` varchar(10) NOT NULL,
  `country` varchar(2) NOT NULL,
  `phonenumber` varchar(20) NOT NULL,
  `bankaccount` varchar(34) NOT NULL,
  `role` varchar(10) NOT NULL DEFAULT 'user',
  `createdAt` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updatedAt` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`userID`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'roland@test.com','scrypt:32768:8:1$PVPeyts6gAQ5xt2l$65ea77454c6b60d43ac87bf8005d3ad4fb4885cc0d2bd60ba0c15ef4992d75c6cd9dae593e51f6c7233745d5737b0dc77807509857b95ae4908347cb6855a89e','Rolandtest','','twee','lindelaan 10','3522 CR','NL','0612345689','NL91ABNA0417164302','admin','2026-04-23 07:38:21','2026-05-07 12:39:39');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-05-07 14:49:22
