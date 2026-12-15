# ELOÏSE LIKES MAKING THINGS
personal website: [ELOISE-LIKES-MAKING-THINGS.com](https://eloise-likes-making-things.com/)

## Updating Lightbox

The site serves checked-in files. Dependabot checks the Lightbox npm package
in `_vendor` weekly. After a version change, refresh the files on the update
branch and commit the resulting changes before merging.

```sh
cd _vendor
npm ci --ignore-scripts
npm run vendor
```

Check the jQuery version in the bundle header when reviewing updates. Lightbox
includes its own copy, so Dependabot cannot update jQuery independently here.
