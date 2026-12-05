# Politique de confidentialité de Pastora

*Dernière mise à jour : 5 décembre 2026*

Pastora est une application iPhone de gestion d'élevage ovin : suivi du troupeau, généalogie, import des certificats d'origine et pilotage de l'éclairage des bâtiments.

**En résumé :** pour utiliser la sauvegarde en ligne, vous créez un compte avec votre adresse e-mail. Les données de votre troupeau (fiches des animaux, données et documents des certificats) sont enregistrées sur votre iPhone et exportées vers la base de données de Pastora, hébergée par Hetzner en Finlande, dans l'Union européenne. Elles servent uniquement à faire fonctionner l'application : elles ne sont ni vendues, ni utilisées pour de la publicité, ni partagées avec d'autres tiers. Face ID et vos réglages restent sur votre iPhone.

## Responsable du traitement

- **Éditeur :** Corvasier (personne physique)
- **Contact :** [adrien.c.72@gmail.com](mailto:adrien.c.72@gmail.com)

## Données exportées vers la base de données

| Donnée | Utilisation |
|--------|-------------|
| Compte : adresse e-mail et mot de passe du compte (conservé uniquement sous forme d'empreinte chiffrée Argon2, jamais en clair) | Identifier votre élevage, vous connecter, confirmer votre adresse à l'inscription (lien envoyé par e-mail, valable 24 heures), vous permettre de choisir un nouveau mot de passe si vous l'avez oublié (lien valable 1 heure) et vous écrire au sujet de votre compte si nécessaire. Aucune lettre d'information ni publicité |
| Fiches des animaux : identifiant, nom, sexe, date de naissance, mère, père | Sauvegarde du troupeau et accès depuis vos appareils |
| Données lues sur les certificats d'origine : race, mode de naissance et d'élevage, pesées (PAT30, PAT70, GMQ), qualification, ascendants, numéro de cheptel du naisseur | Fiches des animaux et généalogie |
| Images et PDF des certificats importés | Consultation du document depuis la fiche de l'animal |

Les certificats peuvent contenir le nom et l'adresse de l'élevage naisseur : ces informations sont traitées comme les autres données du troupeau.

- **Hébergement :** la base de données est hébergée par Hetzner Online GmbH (Allemagne), dans son centre de données en Finlande. Les données restent dans l'Union européenne et ne sont pas transférées hors de l'UE. Hetzner agit comme sous-traitant de l'éditeur : il stocke les données pour son compte et ne peut pas les utiliser à d'autres fins.
- **Envoi des e-mails :** les e-mails de Pastora (confirmation de l'adresse à l'inscription, lien pour changer de mot de passe) sont envoyés depuis une messagerie hébergée par OVHcloud (OVH SAS, France). Seuls votre adresse e-mail et le contenu du message transitent par ce service, qui agit comme sous-traitant de l'éditeur.
- **Sécurité :** les échanges entre l'application et la base de données sont chiffrés (HTTPS). L'accès à la base de données est réservé à l'éditeur et protégé par des identifiants.
- **Base légale :** l'exécution du service que vous avez demandé en créant un compte (gestion et sauvegarde de votre élevage).
- **Durée de conservation :** les données sont conservées tant que votre compte existe. Un animal supprimé dans l'application est supprimé de la base de données. Quand vous supprimez votre compte, votre adresse e-mail et toutes les données de votre élevage sont effacées de la base de données, et des sauvegardes de l'hébergeur dans un délai de 30 jours.

## Données qui restent sur votre iPhone

| Donnée | Utilisation |
|--------|-------------|
| Jetons de connexion à votre compte | Rester connecté sans ressaisir votre mot de passe. Conservés dans le trousseau d'iOS, renouvelés automatiquement, supprimés à la déconnexion. Le mot de passe lui-même n'est jamais enregistré sur l'iPhone |
| Adresse e-mail du compte | Affichée dans Réglages et pré-remplie à la connexion |
| Plan du bâtiment (découpage en pièces) | Écran « Bâtiments » |
| Clé de l'API d'éclairage | Pilotage des lumières. Conservée dans le trousseau d'iOS |
| Réglages : adresse de l'API d'éclairage, préférences d'affichage | Fonctionnement de l'application |

Les fichiers enregistrés sur l'iPhone sont protégés par le chiffrement des données d'iOS : ils ne sont lisibles que lorsque votre iPhone est déverrouillé.

## Autorisations demandées

- **Appareil photo** : uniquement pour scanner un certificat d'origine, lorsque vous choisissez « Scanner des certificats ».
- **Photos** : vous choisissez vous-même les photos à importer dans le sélecteur d'iOS. L'application n'a pas accès au reste de votre photothèque.
- **Fichiers** : vous choisissez vous-même les PDF ou images à importer.
- **Face ID / Touch ID** (facultatif, activable dans Réglages) : verrouille l'application à l'ouverture. La reconnaissance est faite par iOS : l'application reçoit seulement la réponse « déverrouillé » ou « refusé », jamais vos données biométriques.
- **Réseau local** : pour envoyer les commandes d'éclairage au module (par exemple Shelly) installé sur votre propre réseau, à l'adresse que vous avez indiquée.

## Lecture des certificats

La reconnaissance du texte des certificats (photos, scans ou PDF) se fait sur votre iPhone, avec la technologie d'Apple intégrée à iOS. Les données reconnues et le document sont ensuite exportés vers la base de données comme indiqué ci-dessus.

## Services tiers

- **Hébergeur de la base de données** : voir « Données exportées vers la base de données ».
- **Messagerie d'envoi** : OVHcloud, pour les e-mails de confirmation et de changement de mot de passe (voir « Données exportées vers la base de données »).
- **Module d'éclairage** : les commandes sont envoyées directement de votre iPhone vers l'appareil de votre réseau local. L'éditeur n'y a pas accès.
- **Rapports de plantage** : si vous avez activé le partage avec les développeurs dans les réglages d'iOS (ou si vous testez l'application via TestFlight), Apple peut transmettre à l'éditeur des rapports de plantage anonymes. Ce partage est géré par Apple et se désactive dans Réglages › Confidentialité et sécurité › Analyse et améliorations.

Pastora ne contient ni publicité, ni outil de mesure d'audience, ni pistage publicitaire.

## Vos droits

Conformément au Règlement général sur la protection des données (RGPD), vous pouvez demander à accéder à vos données, les rectifier, les supprimer, en limiter le traitement, vous y opposer ou les recevoir dans un format réutilisable. Pour exercer ces droits, écrivez à [adrien.c.72@gmail.com](mailto:adrien.c.72@gmail.com) ; une réponse vous sera apportée dans un délai d'un mois.

Si vous estimez que vos droits ne sont pas respectés, vous pouvez adresser une réclamation à la CNIL ([www.cnil.fr](https://www.cnil.fr)).

## Suppression

- Supprimer un animal dans l'application le supprime de votre iPhone et de la base de données, avec son certificat.
- Vous pouvez supprimer votre compte à tout moment depuis l'application (Réglages › Supprimer mon compte) ou en écrivant à l'adresse ci-dessus. Votre adresse e-mail, vos connexions et toutes les données de votre élevage sont alors immédiatement effacées de la base de données, puis des sauvegardes de l'hébergeur dans un délai de 30 jours. Les données enregistrées sur votre iPhone sont conservées : désinstallez l'application pour les effacer.
- Se déconnecter (Réglages › Se déconnecter) met fin à la connexion sur le serveur et efface les jetons de connexion de l'iPhone, sans supprimer le compte.
- Désinstaller l'application supprime les données enregistrées sur l'iPhone, mais pas votre compte ni les données de la base de données.

## Enfants

Pastora est un outil professionnel destiné aux éleveurs. Il ne s'adresse pas aux enfants et ne collecte pas sciemment de données les concernant.

## Modifications

Cette politique peut être mise à jour, par exemple si l'application évolue. La date en haut de cette page indique la dernière modification.
