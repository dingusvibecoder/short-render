import React from 'react';
import {Composition} from 'remotion';
import {Crypto} from './crypto/Full';
export const Root: React.FC = () => <Composition id="Crypto" component={Crypto} width={1080} height={1920} fps={30} durationInFrames={1063} />;
