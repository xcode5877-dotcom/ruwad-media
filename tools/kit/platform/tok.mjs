import { SignJWT } from "/home/claude/ruwad-os/node_modules/jose/dist/webapi/index.js";
const key = new TextEncoder().encode("local-demo-secret-local-demo-secret-1234567890:kid");
console.log(await new SignJWT({ sid: "kid-me", pv: 0 }).setProtectedHeader({ alg: "HS256" }).setIssuedAt().setExpirationTime("2d").sign(key));
