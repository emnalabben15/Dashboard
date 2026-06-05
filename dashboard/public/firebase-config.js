// Firebase Web SDK config for the Figeac Aero quality dashboard.
// Imported as an ES module from dashboard.html.

import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.5/firebase-app.js";
import {
    getAuth,
    onAuthStateChanged,
    signInWithEmailAndPassword,
    createUserWithEmailAndPassword,
    signOut,
} from "https://www.gstatic.com/firebasejs/10.12.5/firebase-auth.js";
import {
    getFirestore,
    collection,
    doc,
    setDoc,
    onSnapshot,
    query,
    where,
    serverTimestamp,
} from "https://www.gstatic.com/firebasejs/10.12.5/firebase-firestore.js";

const firebaseConfig = {
    apiKey: "AIzaSyABkhwmTrVti0DcIriUsJm_0aF11yvasGc",
    authDomain: "figeacaero-quality-dashb-9a44b.firebaseapp.com",
    projectId: "figeacaero-quality-dashb-9a44b",
    storageBucket: "figeacaero-quality-dashb-9a44b.firebasestorage.app",
    messagingSenderId: "572812849841",
    appId: "1:572812849841:web:65441247dd0da9bb56e890",
};

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const db = getFirestore(app);

const ALLOWED_DOMAIN = "@figeac-aero.com";

window.FB = {
    app,
    auth,
    db,
    ALLOWED_DOMAIN,
    onAuthStateChanged,
    signInWithEmailAndPassword,
    createUserWithEmailAndPassword,
    signOut,
    collection,
    doc,
    setDoc,
    onSnapshot,
    query,
    where,
    serverTimestamp,
};

window.dispatchEvent(new Event("firebase-ready"));
