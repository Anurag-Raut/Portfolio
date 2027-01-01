export const siteConfig = {
  name: 'Anurag Raut',
  title: 'Anurag Raut | Software Engineer',
  description:
    'Software engineer in Mumbai building production AI agents with LangGraph and TypeScript, plus agent runtimes and systems in Rust, Go, and C++.',
  url: 'https://www.anuragroute.com',
  email: 'anurag.raut.86@gmail.com',
  phone: '+91 9561401105',
  location: 'Mumbai, India',
  twitter: 'https://twitter.com/AnuragRaut86',
  ogImage: '/og-image.png',
};

export const socialLinks = [
  { name: 'GitHub', url: 'https://github.com/Anurag-Raut', icon: 'github' },
  { name: 'LinkedIn', url: 'https://linkedin.com/in/anurag-raut', icon: 'linkedin' },
  { name: 'LeetCode', url: 'https://leetcode.com/u/Anurag-Raut', icon: 'leetcode' },
  { name: 'Codeforces', url: 'https://codeforces.com/profile/Anurag-Raut', icon: 'codeforces' },
  { name: 'CodeChef', url: 'https://codechef.com/users/anurag_raut', icon: 'codechef' },
  { name: 'Twitter', url: 'https://twitter.com/AnuragRaut86', icon: 'twitter' },
];

export const sponsorLinks = [
  { name: 'Sponsor on GitHub', url: 'https://github.com/sponsors/Anurag-Raut' },
  { name: 'Buy me a coffee', url: 'https://buymeacoffee.com/anuragraut' },
];

export const education = {
  institution: 'Dwarkadas J. Sanghvi College of Engineering',
  degree: 'Bachelor of Technology in Information Technology',
  period: 'Aug 2021 – Jul 2025',
  cgpa: '8.56',
};

type ExperienceEntry = {
  role: string;
  company?: string;
  location: string;
  period: string;
  points: string[];
};

export const experience: ExperienceEntry[] = [
  {
    role: 'Software Engineer (Founding Team)',
    company: 'Fitmedik',
    location: 'Remote · AI Healthcare SaaS',
    period: 'Aug 2023 – Present',
    points: [
      'Built AIRA, a production AI assistant (LangGraph, Node.js, MongoDB) that senior-care staff use to log care notes, chart vitals, and generate clinical reports. Every database write is idempotent, so AI actions cannot duplicate or corrupt patient records.',
      'Delivered automated 15-minute healthcare data syncs (PointClickCare, ALIS) with Redis rate limiting, policy search over documents (Pinecone RAG), and voice transcription (gRPC).',
      'Owned product delivery across React, React Native, TypeScript, and Node.js, and cut API latency by up to 60% through query indexing, pagination, and Redis caching.',
      'Implemented HIPAA-aligned security (multi-tenant data isolation, encrypted web and mobile authentication, PHI-safe AI guardrails) and automated deployments on Fly.io and Azure with Docker and GitHub Actions, backed by 541 automated Jest and Playwright test suites.',
    ],
  },
];

export const achievements = [
  '2nd runner-up at Bajaj Finserv\u2019s Hackrx 5.0 hackathon.',
  'Knight Badge on LeetCode (Top 3%, max rating 2000).',
  'Contributed to Scaffold ETH-2 migration (Next.js page router \u2192 app router).',
  'Top 15/125 teams in the DuHacks hackathon.',
  'Solved 1000+ problems across platforms.',
  'Global rank 26/17,000+ in CodeChef Starters 60 (Div 4).',
];

export const skills = {
  languages: ['C++', 'Go', 'JavaScript', 'TypeScript', 'SQL'],
  technologies: ['Next.js', 'React.js', 'React Native', 'Node.js', 'RabbitMQ', 'Docker', 'AWS', 'Azure'],
};
